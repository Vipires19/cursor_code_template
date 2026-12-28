# Avisos de terceiros

Este arquivo registra origem e obrigações de componentes do Cursor Code.

A ausência de `LICENSE` individual ou de campo `license` no frontmatter **não** demonstra, isoladamente, ausência de licença aplicável. Antes de copiar ou adaptar texto externo, verificar licença geral do repositório de origem, origem do trecho e obrigações pertinentes.

A licença própria deste repositório permanece pendente. MIT é candidata, não decisão publicada. Este arquivo não concede licença e não atribui MIT às contribuições autorais do Cursor Code.

Conferência da versão 0.4.1: repositório local `claude-code-templates` no commit `51690ba21b6836720b2943f916703c399cfc338e`. Os arquivos `LICENSE` e `LICENSE.txt` copiados coincidem com a origem nesse commit. Não há `NOTICE` na raiz da origem nem nas pastas Apache instaladas.

## Licença geral do repositório de referência

Repositório: `claude-code-templates`  
Commit: `51690ba21b6836720b2943f916703c399cfc338e`  
Licença geral: MIT  
Copyright (c) 2025 Daniel (San) Ávila

O aviso MIT e o copyright acima aplicam-se ao material desse repositório quando a procedência for essa. Pastas sem `LICENSE` próprio continuam sujeitas a essa verificação; a ausência de arquivo individual não autoriza tratar o texto como domínio público.

```
MIT License

Copyright (c) 2025 Daniel (San) Ávila

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Componentes autorais ou consolidados

| Componente | Classe | Origem | Licença | Observação |
|---|---|---|---|---|
| `AGENTS.md`, templates, validador, testes, `CATALOGO.md`, `README.md` | Autoral | Cursor Code | pendente | Texto de integração do template |
| `task-planning` | Consolidado | `concise-planning`; `planning-with-files`; `ai-maestro/planning`; `requirements-clarity`; contribuição pontual de `brainstorming` | Origem MIT; `brainstorming` MIT, Copyright (c) 2025 Jesse Vincent. Skill: licença própria pendente | Versão atual mantida |
| `quality-gate` | Consolidado | `verification-before-completion`; `lint-and-validate`; `test-detect` | Origem MIT. Skill: licença própria pendente | Versão atual mantida |
| `session-handoff` | Adaptado | `session-handoff` | Origem MIT. Skill: licença própria pendente | Versão atual mantida |
| `project-health-check` | Autoral, com referência de método | `cli-tool/components/skills/development/technical-debt-auditor/SKILL.md` | MIT geral, Copyright (c) 2025 Daniel (San) Ávila. Pasta sem `LICENSE` próprio. Skill do Cursor Code: licença própria pendente | Texto autoral. Sem cópia substancial. Sem heatmap, sem relatório da origem e sem score 0–100. O command homônimo não foi copiado |

### Aviso MIT — brainstorming

Origem: `cli-tool/components/skills/development/brainstorming/LICENSE` no commit `51690ba21b6836720b2943f916703c399cfc338e`.

```
MIT License

Copyright (c) 2025 Jesse Vincent

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Skills instaladas a partir do original

| Componente | Classe | Caminho no commit `51690ba2` | Licença | Cópia |
|---|---|---|---|---|
| `architecture` | Adotado | `cli-tool/components/skills/development/architecture/` | MIT geral; pasta sem `LICENSE` próprio | Integral |
| `database-design` | Adotado com exclusão | `cli-tool/components/skills/development/database-design/` | MIT geral; pasta sem `LICENSE` próprio | Sem `scripts/schema_validator.py` |
| `api-patterns` | Adaptado mínimo | `cli-tool/components/skills/development/api-patterns/` | MIT geral; pasta sem `LICENSE` próprio | Sem `scripts/api_validator.py`; seção de script removida; `security-testing.md` marcado como mapa de desenho |
| `code-reviewer` | Adotado | `cli-tool/components/skills/development/code-reviewer/` | MIT no frontmatter; autor `claude-code-templates` | Integral |
| `systematic-debugging` | Adaptado mínimo | `cli-tool/components/skills/development/systematic-debugging/` | MIT, Copyright (c) 2025 Jesse Vincent; `LICENSE` copiado | Caminho do exemplo atualizado para `.agents/skills/` |
| `python-testing-patterns` | Adotado | `cli-tool/components/skills/development/python-testing-patterns/` | MIT geral alegado; pasta comunitária sem `LICENSE` próprio; `source: community` | Integral |
| `javascript-testing-patterns` | Adotado | `cli-tool/components/skills/development/javascript-testing-patterns/` | MIT geral alegado; pasta comunitária sem `LICENSE` próprio; `source: community` | Integral |
| `security-best-practices` | Adotado | `cli-tool/components/skills/security/security-best-practices/` | Apache-2.0; `LICENSE.txt` copiado; autor openai; apêndice da origem permanece `Copyright [yyyy] [name of copyright owner]` | Integral |
| `vulnerability-scanner` | Adotado | `cli-tool/components/skills/security/vulnerability-scanner/` | MIT geral alegado; pasta sem `LICENSE` próprio | Integral |
| `security-threat-model` | Adotado | `cli-tool/components/skills/security/security-threat-model/` | Apache-2.0; `LICENSE.txt` copiado; autor openai no metadata; apêndice da origem permanece `Copyright [yyyy] [name of copyright owner]` | Integral |
| `frontend-design` | Adotado | `cli-tool/components/skills/creative-design/frontend-design/` | Apache-2.0; `LICENSE.txt` copiado; origem sem apêndice de copyright | Integral |
| `accessibility` | Adaptado mínimo | `cli-tool/components/skills/development/accessibility/` | MIT no frontmatter; autor `web-quality-skills`; pasta sem `LICENSE` próprio | Sem `npx lighthouse`, sem `npm install -g` e sem a referência local a `web-quality-audit` |
| `performance-profiling` | Adaptado mínimo | `cli-tool/components/skills/development/performance-profiling/` | MIT geral | Sem `scripts/lighthouse_audit.py` |
| `postgres-best-practices` | Adaptado mínimo | `cli-tool/components/skills/development/postgres-best-practices/` | MIT no frontmatter; autor supabase; pasta sem `LICENSE` próprio | Sem o `AGENTS.md` compilado |

### Aviso MIT — systematic-debugging

Origem: `cli-tool/components/skills/development/systematic-debugging/LICENSE` no commit `51690ba21b6836720b2943f916703c399cfc338e`. O texto também está em `.agents/skills/systematic-debugging/LICENSE`.

```
MIT License

Copyright (c) 2025 Jesse Vincent

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

Os textos Apache-2.0 integrais estão em:

- `.agents/skills/security-best-practices/LICENSE.txt`
- `.agents/skills/security-threat-model/LICENSE.txt`
- `.agents/skills/frontend-design/LICENSE.txt`

Não foi preenchido copyright Apache ausente na origem.

## Agents instalados

| Componente | Classe | Caminho no commit `51690ba2` | Licença | Adaptação |
|---|---|---|---|---|
| `architect-reviewer` | Adaptado mínimo | `cli-tool/components/agents/development-tools/architect-reviewer.md` | MIT geral | Instrução de não modificar artefatos na revisão |
| `code-reviewer` | Adaptado mínimo | `cli-tool/components/agents/development-tools/code-reviewer.md` | MIT geral | Instrução de não modificar código; `AGENTS.md` quando `CLAUDE.md` faltar; escopo do diff sem presumir `HEAD~1`; identificação de segredo sem imprimir valor; auditoria externa só com autorização |
| `test-runner` | Adaptado mínimo | `cli-tool/components/agents/development-team/test-runner.md` | MIT geral | Removido `model: sonnet`; sem edição e sem instalação de dependência; checagem de ambiente antes de integração ou E2E; sem afirmação de isolamento por ausência de `Write`/`Edit` |
| `se-security-reviewer` | Adaptado mínimo | `cli-tool/components/agents/security/se-security-reviewer.md` | MIT geral | Sem modificação de código; achados na conversa por padrão; relatório em arquivo somente com autorização |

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
| `web-quality-audit` | Referenciada pelo original de `accessibility`; não instalada neste catálogo |
| `technical-debt-auditor` | Referência de método de `project-health-check`; não instalada na 0.5.0 |
| `deployment-procedures` | Não instalada na 0.5.0; a skill `architecture` ainda cita o nome |
| Command `project-health-check` | Não adotado; mede entrega e time, com sintaxe de command |

As versões autorais da Fase 3 de `architecture`, `database-design` e `api-design` foram preservadas no checkpoint `6e1e4d049c21fc511175ff8cca66e7f23e2f45f8` e substituídas pelos originais neste lote.
