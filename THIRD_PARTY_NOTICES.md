# Avisos de terceiros

Este arquivo registra origem e obrigações de componentes do Cursor Code.

A ausência de `LICENSE` individual ou de campo `license` no frontmatter **não** demonstra, isoladamente, ausência de licença aplicável. Antes de copiar ou adaptar texto externo, verificar licença geral do repositório de origem, origem do trecho e obrigações pertinentes.

A licença própria deste repositório permanece pendente. MIT é candidata, não decisão publicada. Este arquivo não concede licença e não atribui MIT às contribuições autorais do Cursor Code.

## Licença geral do repositório de referência

Repositório: `claude-code-templates`  
Commit: `51690ba21b6836720b2943f916703c399cfc338e`  
Licença geral: MIT  
Copyright (c) 2025 Daniel (San) Ávila

O aviso MIT e o copyright acima aplicam-se ao material desse repositório quando a procedência for essa. Pastas sem `LICENSE` próprio continuam sujeitas a essa verificação; a ausência de arquivo individual não autoriza tratar o texto como domínio público.

```
MIT License

Copyright (c) 2025 Daniel (San) Ávila
```

## Componentes autorais ou consolidados

| Componente | Classe | Origem | Licença | Observação |
|---|---|---|---|---|
| `AGENTS.md`, templates, validador, testes, `CATALOGO.md`, `README.md` | Autoral | Cursor Code | pendente | Texto de integração do template |
| `task-planning` | Consolidado | `concise-planning`; `planning-with-files`; `ai-maestro/planning`; `requirements-clarity`; contribuição pontual de `brainstorming` | Origem MIT; `brainstorming` MIT, Copyright (c) 2025 Jesse Vincent. Skill: licença própria pendente | Versão atual mantida |
| `quality-gate` | Consolidado | `verification-before-completion`; `lint-and-validate`; `test-detect` | Origem MIT. Skill: licença própria pendente | Versão atual mantida |
| `session-handoff` | Adaptado | `session-handoff` | Origem MIT. Skill: licença própria pendente | Versão atual mantida |

### Aviso MIT — brainstorming

```
MIT License

Copyright (c) 2025 Jesse Vincent
```

## Skills instaladas a partir do original

| Componente | Classe | Caminho no commit `51690ba2` | Licença | Cópia |
|---|---|---|---|---|
| `architecture` | Adotado | `cli-tool/components/skills/development/architecture/` | MIT geral; pasta sem `LICENSE` próprio | Integral |
| `database-design` | Adotado com exclusão | `cli-tool/components/skills/development/database-design/` | MIT geral; pasta sem `LICENSE` próprio | Sem `scripts/schema_validator.py` |
| `api-patterns` | Adaptado mínimo | `cli-tool/components/skills/development/api-patterns/` | MIT geral; pasta sem `LICENSE` próprio | Sem `scripts/api_validator.py`; seção de script removida; `security-testing.md` marcado como mapa de desenho |
| `code-reviewer` | Adotado | `cli-tool/components/skills/development/code-reviewer/` | MIT no frontmatter | Integral |
| `systematic-debugging` | Adaptado mínimo | `cli-tool/components/skills/development/systematic-debugging/` | MIT, Copyright (c) 2025 Jesse Vincent; `LICENSE` copiado | Caminho do exemplo atualizado para `.agents/skills/` |
| `python-testing-patterns` | Adotado | `cli-tool/components/skills/development/python-testing-patterns/` | MIT geral alegado; pasta comunitária sem `LICENSE` próprio | Integral |
| `javascript-testing-patterns` | Adotado | `cli-tool/components/skills/development/javascript-testing-patterns/` | MIT geral alegado; pasta comunitária sem `LICENSE` próprio | Integral |
| `security-best-practices` | Adotado | `cli-tool/components/skills/security/security-best-practices/` | Apache-2.0; `LICENSE.txt` copiado; autor openai; copyright do apêndice incompleto | Integral |
| `vulnerability-scanner` | Adotado | `cli-tool/components/skills/security/vulnerability-scanner/` | MIT geral alegado; pasta sem `LICENSE` próprio | Integral |
| `security-threat-model` | Adotado | `cli-tool/components/skills/security/security-threat-model/` | Apache-2.0; `LICENSE.txt` copiado; copyright do apêndice incompleto | Integral |
| `frontend-design` | Adotado | `cli-tool/components/skills/creative-design/frontend-design/` | Apache-2.0; `LICENSE.txt` copiado; copyright do apêndice incompleto | Integral |
| `accessibility` | Adaptado mínimo | `cli-tool/components/skills/development/accessibility/` | MIT; autor web-quality-skills | Sem `npx lighthouse` e sem `npm install -g` |
| `performance-profiling` | Adaptado mínimo | `cli-tool/components/skills/development/performance-profiling/` | MIT geral | Sem `scripts/lighthouse_audit.py` |
| `postgres-best-practices` | Adaptado mínimo | `cli-tool/components/skills/development/postgres-best-practices/` | MIT no frontmatter; autor supabase; pasta sem `LICENSE` próprio | Sem o `AGENTS.md` compilado |

### Aviso MIT — systematic-debugging

```
MIT License

Copyright (c) 2025 Jesse Vincent
```

Os textos Apache-2.0 integrais estão em:

- `.agents/skills/security-best-practices/LICENSE.txt`
- `.agents/skills/security-threat-model/LICENSE.txt`
- `.agents/skills/frontend-design/LICENSE.txt`

## Agents instalados

| Componente | Classe | Caminho no commit `51690ba2` | Licença | Adaptação |
|---|---|---|---|---|
| `architect-reviewer` | Adaptado mínimo | `cli-tool/components/agents/development-tools/architect-reviewer.md` | MIT geral | Instrução de não modificar artefatos na revisão |
| `code-reviewer` | Adaptado mínimo | `cli-tool/components/agents/development-tools/code-reviewer.md` | MIT geral | Instrução de não modificar código; `AGENTS.md` quando `CLAUDE.md` faltar |
| `test-runner` | Adaptado mínimo | `cli-tool/components/agents/development-team/test-runner.md` | MIT geral | Removido `model: sonnet`; sem edição e sem instalação de dependência |
| `se-security-reviewer` | Adaptado mínimo | `cli-tool/components/agents/security/se-security-reviewer.md` | MIT geral | Sem modificação de código; sem gravar relatório sem pedido |

## Componentes não instalados

| Componente | Motivo |
|---|---|
| `observability-engineer` | Sem `license` no frontmatter e sem `LICENSE` na pasta; origem comunitária |
| `langgraph` | Metadata declara Apache-2.0; pasta sem `LICENSE` |
| `fastapi-pro` | Origem comunitária; sem `LICENSE` na pasta; referência interna a playbook ausente no original |
| `nextjs-app-router-patterns` | Origem comunitária; sem `LICENSE` na pasta |
| `security-auditor` | Não selecionado; auditoria ampla de compliance |
| `owasp-security` | Sem `LICENSE` na pasta |
| `k6-load-testing` | Sem `license` |
| `ui-ux-designer` | CC-BY-4.0; texto não reutilizado |

As versões autorais da Fase 3 de `architecture`, `database-design` e `api-design` foram preservadas no checkpoint `6e1e4d049c21fc511175ff8cca66e7f23e2f45f8` e substituídas pelos originais neste lote.
