#!/usr/bin/env python3
"""Validador estrutural do Cursor Code.

Somente leitura. Sem dependências externas. Sem acesso a serviços.

Valida o catálogo efetivamente instalado do template.

Limites desta validação:
- não é parser YAML universal;
- confere só o frontmatter delimitado por --- e chaves obrigatórias em linha;
- não interpreta listas, âncoras, blocos multilinha complexos nem tipos YAML;
- não comprova descoberta, acionamento ou comportamento na IDE;
- não substitui testes, lint, tipos ou aceite humano;
- referências locais são conferidas quando o arquivo declara caminho relativo conhecido;
- `docs/trabalho/TAREFA_ATUAL.md` é artefato de runtime e não entra nesta checagem.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SKILL_CATALOG = (
    {"name": "task-planning", "disable_model_invocation": False, "authored": True},
    {"name": "quality-gate", "disable_model_invocation": False, "authored": True},
    {"name": "project-health-check", "disable_model_invocation": False, "authored": True},
    {"name": "session-handoff", "disable_model_invocation": True, "authored": True},
    {"name": "architecture", "disable_model_invocation": False, "authored": False},
    {"name": "database-design", "disable_model_invocation": False, "authored": False},
    {"name": "api-patterns", "disable_model_invocation": False, "authored": False},
    {"name": "code-reviewer", "disable_model_invocation": False, "authored": False},
    {"name": "systematic-debugging", "disable_model_invocation": False, "authored": False},
    {"name": "python-testing-patterns", "disable_model_invocation": False, "authored": False},
    {"name": "javascript-testing-patterns", "disable_model_invocation": False, "authored": False},
    {"name": "security-best-practices", "disable_model_invocation": False, "authored": False},
    {"name": "vulnerability-scanner", "disable_model_invocation": False, "authored": False},
    {"name": "security-threat-model", "disable_model_invocation": False, "authored": False},
    {"name": "frontend-design", "disable_model_invocation": False, "authored": False},
    {"name": "accessibility", "disable_model_invocation": False, "authored": False},
    {"name": "performance-profiling", "disable_model_invocation": False, "authored": False},
    {"name": "postgres-best-practices", "disable_model_invocation": False, "authored": False},
)

AGENT_CATALOG = (
    "architect-reviewer",
    "code-reviewer",
    "test-runner",
    "se-security-reviewer",
)

CATALOG_SKILL_NAMES = tuple(item["name"] for item in SKILL_CATALOG)
CORE_SKILLS = ("task-planning", "quality-gate", "session-handoff")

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

REQUIRED_FILES = (
    FOUNDATION_FILES
    + tuple(f".agents/skills/{name}/SKILL.md" for name in CATALOG_SKILL_NAMES)
    + tuple(f".cursor/agents/{name}.md" for name in AGENT_CATALOG)
)
REQUIRED_DIRS = FOUNDATION_DIRS + tuple(
    f".agents/skills/{name}" for name in CATALOG_SKILL_NAMES
)

ALLOWED_SKILL_ENTRIES = frozenset({".gitkeep", *CATALOG_SKILL_NAMES})
ALLOWED_AGENT_ENTRIES = frozenset({".gitkeep", *(f"{name}.md" for name in AGENT_CATALOG)})
ALLOWED_RULE_ENTRIES = frozenset({".gitkeep"})

FRONTMATTER_REQUIRED = ("name", "description")
ORIGIN_KEYS = ("origin-repo", "origin-commit", "origin-paths", "origin-license", "reuse-class")
LOCAL_REF_PATTERN = re.compile(
    r"`((?:templates|references|rules|resources|scripts)/[A-Za-z0-9._/-]+\.(?:md|txt|py|sh|json|ya?ml)|(?:templates|references)/[A-Za-z0-9._/-]+\.(?:md|txt))`"
)
SIBLING_MD_PATTERN = re.compile(r"`([A-Za-z0-9._-]+\.md)`")

AGENTS_MD_MAX_LINES = 80
VERSION_PATTERN_PREFIX = "0."
PHASE_LABEL = "catálogo do template"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Valida a estrutura do Cursor Code. Não modifica arquivos."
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


def catalog_entry(skill_name: str) -> dict[str, object] | None:
    for item in SKILL_CATALOG:
        if item["name"] == skill_name:
            return item
    return None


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


def extract_frontmatter(text: str) -> str | None:
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        return None
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    for index, line in enumerate(lines[1:], start=1):
        if line.strip() == "---":
            return "\n".join(lines[1:index])
    return None


def frontmatter_has_key(frontmatter: str, key: str) -> bool:
    pattern = re.compile(rf"^[ \t]*{re.escape(key)}\s*:", re.MULTILINE)
    return pattern.search(frontmatter) is not None


def frontmatter_value(frontmatter: str, key: str) -> str | None:
    pattern = re.compile(rf"^[ \t]*{re.escape(key)}\s*:\s*(.*)$", re.MULTILINE)
    match = pattern.search(frontmatter)
    if match is None:
        return None
    value = match.group(1).strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {'"', "'"}:
        value = value[1:-1]
    return value


def declared_local_refs(text: str) -> list[str]:
    found: list[str] = []
    for match in LOCAL_REF_PATTERN.finditer(text):
        relative = match.group(1)
        if relative not in found:
            found.append(relative)
    return found


def declared_sibling_mds(text: str) -> list[str]:
    found: list[str] = []
    for match in SIBLING_MD_PATTERN.finditer(text):
        relative = match.group(1)
        if relative not in found:
            found.append(relative)
    return found


def check_skill(root: Path, skill_name: str) -> list[str]:
    errors: list[str] = []
    skill_dir = root / ".agents" / "skills" / skill_name
    skill_file = skill_dir / "SKILL.md"
    if not skill_dir.is_dir():
        errors.append(f"skill obrigatória ausente: {skill_name}")
        return errors
    if not skill_file.is_file():
        errors.append(f"SKILL.md ausente: .agents/skills/{skill_name}/SKILL.md")
        return errors

    text = skill_file.read_text(encoding="utf-8")
    frontmatter = extract_frontmatter(text)
    relative = f".agents/skills/{skill_name}/SKILL.md"
    if frontmatter is None:
        errors.append(f"frontmatter obrigatório ausente: {relative}")
        return errors

    for key in FRONTMATTER_REQUIRED:
        if not frontmatter_has_key(frontmatter, key):
            errors.append(f"frontmatter sem {key}: {relative}")

    name = frontmatter_value(frontmatter, "name")
    if name is not None and name != skill_name:
        errors.append(
            f"nome incompatível com diretório: {relative} declara {name!r}"
        )

    entry = catalog_entry(skill_name)
    authored = bool(entry and entry["authored"])
    if authored:
        license_value = frontmatter_value(frontmatter, "license")
        if license_value is not None and license_value.upper() == "MIT":
            errors.append(
                f"license: MIT no frontmatter atribui licença própria ainda pendente: {relative}"
            )
        if not frontmatter_has_key(frontmatter, "metadata"):
            errors.append(f"frontmatter sem metadata: {relative}")
        for key in ORIGIN_KEYS:
            if not frontmatter_has_key(frontmatter, key):
                errors.append(f"metadata de origem ausente ({key}): {relative}")
        pending = frontmatter_value(frontmatter, "cursor-code-license")
        if pending != "pending":
            errors.append(
                f"metadata deve declarar cursor-code-license: pending: {relative}"
            )

    requires_manual = bool(entry and entry["disable_model_invocation"])
    if requires_manual:
        disabled = frontmatter_value(frontmatter, "disable-model-invocation")
        if disabled != "true":
            errors.append(
                f"{skill_name} deve declarar disable-model-invocation: true"
            )
    elif frontmatter_has_key(frontmatter, "disable-model-invocation"):
        errors.append(
            f"disable-model-invocation só é permitido em session-handoff: {relative}"
        )

    for declared in declared_local_refs(text):
        candidate = root / declared
        skill_relative = skill_dir / declared
        if not candidate.is_file() and not skill_relative.is_file():
            errors.append(f"referência local inexistente: {relative} -> {declared}")

    content_mds = {
        path.name
        for path in skill_dir.iterdir()
        if path.is_file() and path.suffix == ".md" and path.name != "SKILL.md"
    }
    if content_mds:
        for sibling in declared_sibling_mds(text):
            if sibling in content_mds or sibling in {
                "SKILL.md",
                "AGENTS.md",
                "README.md",
                "CATALOGO.md",
                "CHANGELOG.md",
                "CLAUDE.md",
            }:
                continue
            if f"| `{sibling}` |" in text:
                errors.append(f"referência local inexistente: {relative} -> {sibling}")
    return errors


def check_agent(root: Path, agent_name: str) -> list[str]:
    errors: list[str] = []
    relative = f".cursor/agents/{agent_name}.md"
    path = root / relative
    if not path.is_file():
        errors.append(f"agent obrigatório ausente: {relative}")
        return errors
    text = path.read_text(encoding="utf-8")
    frontmatter = extract_frontmatter(text)
    if frontmatter is None:
        errors.append(f"frontmatter obrigatório ausente: {relative}")
        return errors
    for key in FRONTMATTER_REQUIRED:
        if not frontmatter_has_key(frontmatter, key):
            errors.append(f"frontmatter sem {key}: {relative}")
    name = frontmatter_value(frontmatter, "name")
    if name is not None and name != agent_name:
        errors.append(f"nome incompatível com arquivo: {relative} declara {name!r}")
    lowered = text.lower()
    if "do not modify" not in lowered and "não modifi" not in lowered:
        errors.append(
            f"agent de revisão ou análise deve instruir a não modificar código: {relative}"
        )
    return errors


def check_catalog_skills(root: Path) -> list[str]:
    errors: list[str] = []
    for skill_name in CATALOG_SKILL_NAMES:
        errors.extend(check_skill(root, skill_name))
    return errors


def check_catalog_agents(root: Path) -> list[str]:
    errors: list[str] = []
    for agent_name in AGENT_CATALOG:
        errors.extend(check_agent(root, agent_name))
    return errors


def check_out_of_scope_catalog(root: Path) -> list[str]:
    errors: list[str] = []
    skills_dir = root / ".agents" / "skills"
    if skills_dir.is_dir():
        for entry in sorted(skills_dir.iterdir(), key=lambda path: path.name):
            if entry.name not in ALLOWED_SKILL_ENTRIES:
                errors.append(
                    f"componente fora do {PHASE_LABEL}: .agents/skills/{entry.name}"
                )
    agents_dir = root / ".cursor" / "agents"
    if agents_dir.is_dir():
        for entry in sorted(agents_dir.iterdir(), key=lambda path: path.name):
            if entry.name not in ALLOWED_AGENT_ENTRIES:
                errors.append(
                    f"componente fora do {PHASE_LABEL}: .cursor/agents/{entry.name}"
                )
    rules_dir = root / ".cursor" / "rules"
    if rules_dir.is_dir():
        for entry in sorted(rules_dir.iterdir(), key=lambda path: path.name):
            if entry.name not in ALLOWED_RULE_ENTRIES:
                errors.append(
                    f"componente fora do {PHASE_LABEL}: .cursor/rules/{entry.name}"
                )
    skill_names = list(CATALOG_SKILL_NAMES)
    if len(skill_names) != len(set(skill_names)):
        errors.append("catálogo de skills contém nome duplicado")
    if len(AGENT_CATALOG) != len(set(AGENT_CATALOG)):
        errors.append("catálogo de agents contém nome duplicado")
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
    errors.extend(check_catalog_skills(root))
    errors.extend(check_catalog_agents(root))
    errors.extend(check_out_of_scope_catalog(root))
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
    print("catálogo: " + ", ".join(CATALOG_SKILL_NAMES))
    print("agents: " + ", ".join(AGENT_CATALOG))
    print("limites: validação estrutural; não é parser YAML universal")
    return 0


if __name__ == "__main__":
    sys.exit(main())
