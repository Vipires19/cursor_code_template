#!/usr/bin/env python3
"""Testes do validador estrutural.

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

CATALOG_SKILLS = (
    "task-planning",
    "quality-gate",
    "project-health-check",
    "session-handoff",
    "architecture",
    "database-design",
    "api-patterns",
    "code-reviewer",
    "systematic-debugging",
    "python-testing-patterns",
    "javascript-testing-patterns",
    "security-best-practices",
    "vulnerability-scanner",
    "security-threat-model",
    "frontend-design",
    "accessibility",
    "performance-profiling",
    "postgres-best-practices",
)

CATALOG_AGENTS = (
    "architect-reviewer",
    "code-reviewer",
    "test-runner",
    "se-security-reviewer",
)

AUTHORED_SKILLS = frozenset(
    {"task-planning", "quality-gate", "project-health-check", "session-handoff"}
)

FOUNDATION_FILES = (
    "AGENTS.md",
    "README.md",
    "CHANGELOG.md",
    "CATALOGO.md",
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
    "docs/ARQUITETURA.md",
    "docs/trabalho/.gitkeep",
    "docs/handoffs/.gitkeep",
    "scripts/validate_structure.py",
    "tests/test_validate_structure.py",
    ".agents/skills/.gitkeep",
    ".cursor/agents/.gitkeep",
    ".cursor/rules/.gitkeep",
)

REQUIRED_FILES = (
    FOUNDATION_FILES
    + tuple(f".agents/skills/{name}/SKILL.md" for name in CATALOG_SKILLS)
    + tuple(f".cursor/agents/{name}.md" for name in CATALOG_AGENTS)
)

FOUNDATION_DIRS = (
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

REQUIRED_DIRS = FOUNDATION_DIRS + tuple(
    f".agents/skills/{name}" for name in CATALOG_SKILLS
)


def write_file(root: Path, relative: str, content: str) -> None:
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def skill_markdown(
    name: str,
    *,
    disable_model_invocation: bool = False,
    extra_body: str = "",
    declared_name: str | None = None,
    include_frontmatter: bool = True,
    include_origin: bool = True,
) -> str:
    skill_name = declared_name if declared_name is not None else name
    if not include_frontmatter:
        return f"# {skill_name}\n\nSem frontmatter.\n"
    lines = [
        "---",
        f"name: {skill_name}",
        f"description: Skill de fixture {skill_name}.",
    ]
    if disable_model_invocation:
        lines.append("disable-model-invocation: true")
        lines.append("user-invocable: true")
    if include_origin:
        lines.append("metadata:")
        lines.extend(
            [
                "  origin-repo: fixture",
                '  origin-commit: "0000000"',
                "  origin-paths: fixture",
                "  origin-license: MIT",
                "  reuse-class: CRIAR",
                "  cursor-code-license: pending",
            ]
        )
    lines.extend(["---", "", f"# {skill_name}", "", extra_body, ""])
    return "\n".join(lines)


def agent_markdown(name: str, *, declared_name: str | None = None) -> str:
    agent_name = declared_name if declared_name is not None else name
    return (
        "---\n"
        f"name: {agent_name}\n"
        f"description: Agent de fixture {agent_name}.\n"
        "---\n\n"
        "Do not modify code during review.\n"
    )


def build_valid_fixture(root: Path) -> None:
    for relative in REQUIRED_DIRS:
        (root / relative).mkdir(parents=True, exist_ok=True)
    contents = {
        "AGENTS.md": "# Cursor Code\n\nPolítica curta da fundação.\n",
        "README.md": "# Fixture\n",
        "CHANGELOG.md": "# Changelog\n",
        "CATALOGO.md": "# Catálogo\n",
        "THIRD_PARTY_NOTICES.md": "# Avisos\n",
        ".cursor-code-version": "0.4.0\n",
        ".gitignore": "*.pyc\n",
        "templates/tarefa-atual.md": "# Tarefa\n",
        "templates/handoff.md": "# Handoff\n",
        "templates/delegacao.md": "# Delegação\n",
        "templates/quality-gate.md": "# Quality gate\n",
        "templates/adr.md": "# ADR\n",
        "templates/threat-model.md": "# Threat model\n",
        "templates/agents-consumidor.md": "# Consumidor\n",
        "docs/DECISOES.md": "# Decisões\n",
        "docs/ARQUITETURA.md": "# Arquitetura\n",
        "docs/trabalho/.gitkeep": "",
        "docs/handoffs/.gitkeep": "",
        "scripts/validate_structure.py": "# fixture\n",
        "tests/test_validate_structure.py": "# fixture\n",
        ".agents/skills/.gitkeep": "",
        ".cursor/agents/.gitkeep": "",
        ".cursor/rules/.gitkeep": "",
        "docs/trabalho/TAREFA_ATUAL.md": "# Tarefa atual\n",
    }
    for name in CATALOG_SKILLS:
        contents[f".agents/skills/{name}/SKILL.md"] = skill_markdown(
            name,
            disable_model_invocation=(name == "session-handoff"),
            include_origin=(name in AUTHORED_SKILLS),
            extra_body=(
                "Use `templates/tarefa-atual.md`."
                if name == "task-planning"
                else "Use `templates/handoff.md` e `docs/trabalho/TAREFA_ATUAL.md`."
                if name == "session-handoff"
                else "Use `templates/quality-gate.md`."
                if name == "quality-gate"
                else "Conteúdo de fixture."
            ),
        )
    for name in CATALOG_AGENTS:
        contents[f".cursor/agents/{name}.md"] = agent_markdown(name)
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

    def test_empty_catalog_is_rejected(self) -> None:
        for name in CATALOG_SKILLS:
            shutil.rmtree(self.root / ".agents" / "skills" / name)
        result = run_validator(self.root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("REPROVADO", result.stdout)
        self.assertIn("task-planning", result.stdout)
        self.assertIn("architecture", result.stdout)

    def test_validator_does_not_modify_analyzed_structure(self) -> None:
        before = fingerprint(self.root)
        result = run_validator(self.root)
        after = fingerprint(self.root)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(before, after)

    def test_repository_catalog_is_valid(self) -> None:
        result = run_validator(REPO_ROOT)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_missing_required_skill_exits_nonzero(self) -> None:
        shutil.rmtree(self.root / ".agents" / "skills" / "quality-gate")
        result = run_validator(self.root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("quality-gate", result.stdout)

    def test_missing_api_patterns_exits_nonzero(self) -> None:
        shutil.rmtree(self.root / ".agents" / "skills" / "api-patterns")
        result = run_validator(self.root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("api-patterns", result.stdout)

    def test_missing_skill_md_exits_nonzero(self) -> None:
        (self.root / ".agents" / "skills" / "task-planning" / "SKILL.md").unlink()
        result = run_validator(self.root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("SKILL.md ausente", result.stdout)

    def test_missing_frontmatter_exits_nonzero(self) -> None:
        write_file(
            self.root,
            ".agents/skills/task-planning/SKILL.md",
            skill_markdown("task-planning", include_frontmatter=False),
        )
        result = run_validator(self.root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("frontmatter obrigatório ausente", result.stdout)

    def test_name_mismatch_exits_nonzero(self) -> None:
        write_file(
            self.root,
            ".agents/skills/architecture/SKILL.md",
            skill_markdown("architecture", declared_name="architect", include_origin=False),
        )
        result = run_validator(self.root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("nome incompatível com diretório", result.stdout)

    def test_missing_local_reference_exits_nonzero(self) -> None:
        write_file(
            self.root,
            ".agents/skills/database-design/SKILL.md",
            skill_markdown(
                "database-design",
                include_origin=False,
                extra_body="Leia `references/arquivo-inexistente.md`.",
            ),
        )
        result = run_validator(self.root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("referência local inexistente", result.stdout)
        self.assertIn("references/arquivo-inexistente.md", result.stdout)

    def test_out_of_scope_skill_exits_nonzero(self) -> None:
        write_file(
            self.root,
            ".agents/skills/code-review/SKILL.md",
            skill_markdown("code-review", include_origin=False),
        )
        result = run_validator(self.root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("fora do", result.stdout)

    def test_missing_origin_metadata_exits_nonzero(self) -> None:
        write_file(
            self.root,
            ".agents/skills/session-handoff/SKILL.md",
            skill_markdown(
                "session-handoff",
                disable_model_invocation=True,
                include_origin=False,
            ),
        )
        result = run_validator(self.root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("metadata de origem ausente", result.stdout)

    def test_core_skill_still_required(self) -> None:
        shutil.rmtree(self.root / ".agents" / "skills" / "session-handoff")
        result = run_validator(self.root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("session-handoff", result.stdout)

    def test_missing_agent_exits_nonzero(self) -> None:
        (self.root / ".cursor" / "agents" / "test-runner.md").unlink()
        result = run_validator(self.root)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("test-runner", result.stdout)

    def test_adopted_skill_without_origin_metadata_is_accepted(self) -> None:
        write_file(
            self.root,
            ".agents/skills/architecture/SKILL.md",
            skill_markdown("architecture", include_origin=False),
        )
        result = run_validator(self.root)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
