# Avisos de terceiros

Este arquivo registra origem e obrigações de componentes do Cursor Code.

A ausência de `LICENSE` individual ou de campo `license` no frontmatter **não** demonstra, isoladamente, ausência de licença aplicável. Antes de copiar ou adaptar texto externo, verificar licença geral do repositório de origem, origem do trecho e obrigações pertinentes.

A licença própria deste repositório permanece pendente. MIT é candidata, não decisão publicada. Este arquivo não concede licença e não atribui MIT às contribuições autorais do Cursor Code.

As skills do núcleo não declaram `license: MIT` no frontmatter. A licença MIT registrada abaixo vale para o material externo reaproveitado. As obrigações de atribuição desses terceiros permanecem. A licença própria de cada skill permanece pendente.

## Classificação

| Classe | Significado |
|---|---|
| Autoral | Texto original do Cursor Code |
| Adotado | Componente externo incorporado com alteração mínima |
| Adaptado | Componente externo reescrito para o layout e os contratos da V1 |
| Consolidado | Combinação de fontes, com texto original de integração |

## Licença geral do repositório de referência

Repositório: `/home/vipires/projetos/claude-code-templates`  
Commit: `51690ba21b6836720b2943f916703c399cfc338e`  
Licença geral: MIT  
Copyright (c) 2025 Daniel (San) Ávila

O aviso MIT e o copyright acima aplicam-se ao material desse repositório quando a procedência for essa. Pastas sem `LICENSE` próprio continuam sujeitas a essa verificação; a ausência de arquivo individual não autoriza tratar o texto como domínio público.

## Fase 1 — Fundação

Nenhum componente externo foi incorporado nesta fase.

| Componente | Classe | Origem | Licença | Observação |
|---|---|---|---|---|
| `AGENTS.md` | Autoral | Cursor Code | pendente | Política always-on original |
| templates | Autoral | Cursor Code | pendente | Contratos originais |
| `scripts/validate_structure.py` | Autoral | Cursor Code | pendente | Validador estrutural original |
| `tests/` | Autoral | Cursor Code | pendente | Testes da fundação |

## Fase 2 — Núcleo operacional

| Componente | Classe | Origem | Caminhos no commit `51690ba2` | Licença | Observação |
|---|---|---|---|---|---|
| `task-planning` | Consolidado | `concise-planning`; `planning-with-files`; `ai-maestro/planning`; `requirements-clarity`; contribuição pontual de `brainstorming` | `cli-tool/components/skills/productivity/concise-planning/SKILL.md`; `cli-tool/components/skills/productivity/planning-with-files/`; `cli-tool/components/skills/ai-maestro/planning/SKILL.md`; `cli-tool/components/skills/productivity/requirements-clarity/SKILL.md`; `cli-tool/components/skills/development/brainstorming/` | Origem: MIT geral; `brainstorming` MIT, Copyright (c) 2025 Jesse Vincent. Skill V1: licença própria pendente | Sem hooks, scripts, score 0–100 ou PRD paralelo. Procedimentos preservados e reescritos para um único arquivo de tarefa. Texto de integração é autoral. |
| `quality-gate` | Consolidado | `verification-before-completion`; `lint-and-validate`; `test-detect` | `cli-tool/components/skills/development/verification-before-completion/SKILL.md`; `cli-tool/components/skills/development/lint-and-validate/`; `cli-tool/components/skills/development/test-detect/SKILL.md` | Origem: MIT geral; pastas sem `LICENSE` próprio. Skill V1: licença própria pendente | Cópia literal substancial de `lint-and-validate` e `test-detect` não foi feita. Política de estados e P0–P3 é original da V1. Sem `--fix` e sem `npx` instalador. |
| `session-handoff` | Adaptado | `session-handoff` | `cli-tool/components/skills/enterprise-communication/session-handoff/` | Origem: MIT geral; pasta sem `LICENSE` próprio. Skill V1: licença própria pendente | Modos criar/retomar, checklist e recusa de segredo preservados. Scripts, evals e `.claude/handoffs/` não entram. Invocação manual e ponteiro para a tarefa são autorais. |

### Aviso MIT — brainstorming

```
MIT License

Copyright (c) 2025 Jesse Vincent
```

A contribuição usada em `task-planning` limita-se ao procedimento de ler o repositório antes de perguntar. O texto da skill V1 não reproduz o `SKILL.md` original.

### Aviso MIT — repositório de referência

```
MIT License

Copyright (c) 2025 Daniel (San) Ávila
```

## Fase 3 — Arquitetura, banco de dados e API

| Componente | Classe | Origem | Caminhos no commit `51690ba2` | Licença | Observação |
|---|---|---|---|---|---|
| `architecture` | Consolidado | `architecture`; critério de ADR de `architecture-decision-records` | `cli-tool/components/skills/development/architecture/`; `cli-tool/components/skills/development/architecture-decision-records/SKILL.md` | Origem: MIT geral; pastas sem `LICENSE` próprio. Skill V1: licença própria pendente | Leitura seletiva, simplicidade, trade-off e critério de ADR preservados. `allowed-tools` Claude, cinco templates longos e `docs/architecture/` não entram. Texto de integração é autoral. |
| `database-design` | Adaptado | `database-design` | `cli-tool/components/skills/development/database-design/` | Origem: MIT geral; pasta sem `LICENSE` próprio. Skill V1: licença própria pendente | Schema, índice de desenho, migration expand/contract e recusa de default PostgreSQL preservados. `scripts/schema_validator.py` e `optimization.md` não entram. Independência de SQLAlchemy/Alembic é autoral. |
| `api-design` | Adaptado | `api-patterns` | `cli-tool/components/skills/development/api-patterns/` | Origem: MIT geral; pasta sem `LICENSE` próprio. Skill V1: licença própria pendente | Mapa seletivo de estilo, contrato, erro, paginação, versão e auth preservado. `scripts/api_validator.py` não entra. `security-testing.md` virou critério de desenho, sem teste ofensivo. Nome `api-design` é o da V1. |

## Componentes previstos, ainda não incorporados

As demais 11 skills e os 4 subagents da V1 ainda não existem neste repositório. Quando forem implementados, cada um entra nesta tabela com classe, origem, commit, caminhos e obrigações.

Pendências que bloqueiam cópia literal, até nova verificação:

- `owasp-security` sem `LICENSE` na pasta;
- `k6-load-testing` sem `license`;
- `observability-engineer` sem `license` no frontmatter;
- Apache-2.0 de `frontend-design` sem copyright preenchido;
- texto CC-BY de `ui-ux-designer` não entra;
- Superpowers: preservar MIT e crédito de Jesse Vincent se houver trecho.
