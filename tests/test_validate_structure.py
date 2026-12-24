#!/usr/bin/env python3
"""Testes do validador estrutural da fundação.

Usa fixtures temporárias. Não remove arquivos reais do repositório.
"""

from __future__ import annotations

import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
VALIDATOR = REPO_ROOT / "scripts" / "validate_structure.py"

REQUIRED_FILES = (
    "AGENTS.md",
    "README.md",
    "CHANGELOG.md",
    "THIRD_PARTY_NOTICES.md",
    ".cursor-code-version",
    ".gitignore",
    "templates/tarefa-atual.md",
    "templates/handoff.md",
    "templates/delegacao.md",
    "templates/quality-gate.md",
    "templates/adr.md",
    "templates/threat-model.md",
    "templates/agents-consumidor.md",
    "docs/DECISOES.md",
    "docs/trabalho/.gitkeep",
    "docs/handoffs/.gitkeep",
    "scripts/validate_structure.py",
    "tests/test_validate_structure.py",
    ".agents/skills/.gitkeep",
    ".cursor/agents/.gitkeep",
    ".cursor/rules/.gitkeep",
)

REQUIRED_DIRS = (
    ".agents/skills",
    ".cursor/agents",
    ".cursor/rules",
    "templates",
    "docs",
    "docs/trabalho",
    "docs/handoffs",
    "scripts",
    "tests",
)


def write_file(root: Path, relative: str, content: str) -> None:
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def build_valid_fixture(root: Path) -> None:
    for relative in REQUIRED_DIRS:
        (root / relative).mkdir(parents=True, exist_ok=True)
    contents = {
        "AGENTS.md": "# Cursor Code\n\nPolítica curta da fundação.\n",
        "README.md": "# Fixture\n",
        "CHANGELOG.md": "# Changelog\n",
        "THIRD_PARTY_NOTICES.md": "# Avisos\n",
        ".cursor-code-version": "0.1.0\n",
        ".gitignore": "*.pyc\n",
        "templates/tarefa-atual.md": "# Tarefa\n",
        "templates/handoff.md": "# Handoff\n",
        "templates/delegacao.md": "# Delegação\n",
        "templates/quality-gate.md": "# Quality gate\n",
        "templates/adr.md": "# ADR\n",
        "templates/threat-model.md": "# Threat model\n",
        "templates/agents-consumidor.md": "# Consumidor\n",
        "docs/DECISOES.md": "# Decisões\n",
        "docs/trabalho/.gitkeep": "",
        "docs/handoffs/.gitkeep": "",
        "scripts/validate_structure.py": "# fixture\n",
        "tests/test_validate_structure.py": "# fixture\n",
        ".agents/skills/.gitkeep": "",
        ".cursor/agents/.gitkeep": "",
        ".cursor/rules/.gitkeep": "",
    }
    for relative, content in contents.items():
        write_file(root, relative, content)


def run_validator(root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(VALIDATOR), "--root", str(root)],
        check=False,
        capture_output=True,
        text=True,
    )


def fingerprint(root: Path) -> str:
    digest = hashlib.sha256()
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames.sort()
        for name in sorted(filenames):
            path = Path(dirpath) / name
            relative = path.relative_to(root).as_posix()
            digest.update(relative.encode("utf-8"))
            digest.update(b"\0")
            digest.update(path.read_bytes())
            digest.update(b"\0")
    return digest.hexdigest()


class ValidateStructureTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        build_valid_fixture(self.root)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_valid_structure_exits_zero(self) -> None:
        result = run_validator(self.root)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("APROVADO", result.stdout)

    def test_missing_required_file_exits_nonzero(self) -> None:
        (self.root / "templates" / "handoff.md").unlink()
        result = run_validator(self.root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("REPROVADO", result.stdout)
        self.assertIn("templates/handoff.md", result.stdout)

    def test_missing_required_directory_exits_nonzero(self) -> None:
        shutil.rmtree(self.root / "docs" / "handoffs")
        result = run_validator(self.root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("REPROVADO", result.stdout)
        self.assertIn("docs/handoffs", result.stdout)

    def test_empty_catalog_is_allowed(self) -> None:
        skills = list((self.root / ".agents" / "skills").iterdir())
        agents = list((self.root / ".cursor" / "agents").iterdir())
        rules = list((self.root / ".cursor" / "rules").iterdir())
        self.assertEqual([path.name for path in skills], [".gitkeep"])
        self.assertEqual([path.name for path in agents], [".gitkeep"])
        self.assertEqual([path.name for path in rules], [".gitkeep"])
        result = run_validator(self.root)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("catálogo vazio: permitido", result.stdout)

    def test_validator_does_not_modify_analyzed_structure(self) -> None:
        before = fingerprint(self.root)
        result = run_validator(self.root)
        after = fingerprint(self.root)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(before, after)

    def test_repository_foundation_is_valid(self) -> None:
        result = run_validator(REPO_ROOT)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
