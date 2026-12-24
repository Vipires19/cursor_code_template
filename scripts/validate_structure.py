#!/usr/bin/env python3
"""Validador estrutural da fundação do Cursor Code.

Somente leitura. Sem dependências externas. Sem acesso a serviços.
Catálogo vazio de skills, agents e rules é permitido nesta fase.
Fases seguintes podem ampliar REQUIRED_FILES, REQUIRED_DIRS e as checagens.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

# Fundação da Fase 1. Ampliar nas fases seguintes; não validar skills ainda inexistentes.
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

# Catálogo vazio: só .gitkeep. Qualquer outro arquivo de skill/agent/rule
# fica para validação das fases seguintes.
CATALOG_DIRS = (
    ".agents/skills",
    ".cursor/agents",
    ".cursor/rules",
)

AGENTS_MD_MAX_LINES = 80
VERSION_PATTERN_PREFIX = "0."


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Valida a estrutura da fundação do Cursor Code. Não modifica arquivos."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=None,
        help="Raiz a validar. Padrão: diretório pai de scripts/.",
    )
    return parser.parse_args(argv)


def default_root() -> Path:
    return Path(__file__).resolve().parent.parent


def check_required_dirs(root: Path) -> list[str]:
    errors: list[str] = []
    for relative in REQUIRED_DIRS:
        path = root / relative
        if not path.is_dir():
            errors.append(f"diretório obrigatório ausente: {relative}")
    return errors


def check_required_files(root: Path) -> list[str]:
    errors: list[str] = []
    for relative in REQUIRED_FILES:
        path = root / relative
        if not path.is_file():
            errors.append(f"arquivo obrigatório ausente: {relative}")
        elif path.stat().st_size == 0 and not relative.endswith(".gitkeep"):
            errors.append(f"arquivo obrigatório vazio: {relative}")
    return errors


def check_agents_md(root: Path) -> list[str]:
    path = root / "AGENTS.md"
    if not path.is_file():
        return []
    lines = path.read_text(encoding="utf-8").splitlines()
    if len(lines) > AGENTS_MD_MAX_LINES:
        return [
            f"AGENTS.md excede {AGENTS_MD_MAX_LINES} linhas ({len(lines)}). Mantenha a política curta."
        ]
    return []


def check_version(root: Path) -> list[str]:
    path = root / ".cursor-code-version"
    if not path.is_file():
        return []
    version = path.read_text(encoding="utf-8").strip()
    if not version:
        return [".cursor-code-version está vazio"]
    if version.startswith("1."):
        return [
            f".cursor-code-version declara {version}; a V1 completa ainda não pode ser declarada"
        ]
    if not version.startswith(VERSION_PATTERN_PREFIX):
        return [
            f".cursor-code-version deve usar SemVer 0.y.z no estágio atual; encontrado: {version}"
        ]
    return []


def check_empty_catalog_allowed(root: Path) -> list[str]:
    """Catálogo vazio é válido. Esta função existe para deixar a regra explícita."""
    errors: list[str] = []
    for relative in CATALOG_DIRS:
        path = root / relative
        if not path.is_dir():
            continue
        # Não exige SKILL.md, agent definitivo nem rule permanente.
        _ = list(path.iterdir())
    return errors


def validate(root: Path) -> list[str]:
    root = root.resolve()
    if not root.is_dir():
        return [f"raiz inexistente ou não é diretório: {root}"]

    errors: list[str] = []
    errors.extend(check_required_dirs(root))
    errors.extend(check_required_files(root))
    errors.extend(check_agents_md(root))
    errors.extend(check_version(root))
    errors.extend(check_empty_catalog_allowed(root))
    return errors


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    root = args.root if args.root is not None else default_root()
    errors = validate(root)
    if errors:
        print("REPROVADO")
        for error in errors:
            print(f"- {error}")
        return 1
    print("APROVADO")
    print(f"raiz: {root.resolve()}")
    print("catálogo vazio: permitido")
    return 0


if __name__ == "__main__":
    sys.exit(main())
