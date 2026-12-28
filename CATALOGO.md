# Catálogo

Referência prática para elaborar prompts. Não substitui o `SKILL.md` nem o arquivo do agent.

Origem externa padrão: repositório `claude-code-templates`, commit `51690ba21b6836720b2943f916703c399cfc338e`.

Acionamento de skill: citar o nome no prompt, ou deixar a `description` candidatar o uso. `session-handoff` só entra pelo menu `/` ou pedido explícito.

Acionamento de agent: pedir a delegação pelo nome, com escopo, arquivos e o que não fazer. O agente principal confere o diff.

## Skills

### `task-planning`

| Campo | Valor |
|---|---|
| Tipo | skill |
| Finalidade | Plano curto e estado da tarefa em um único arquivo |
| Quando utilizar | Vários passos, risco médio ou alto, pausa, retomada |
| Como acionar | Nome no prompt, ou tarefa moderada/complexa |
| Caminho | `.agents/skills/task-planning/SKILL.md` |
| Origem | Consolidação autoral a partir de componentes MIT do repositório de referência |
| Adaptações | Mantida a versão atual do núcleo |
| Limitações | Não usar em tarefa simples; description não garante seletividade |

### `quality-gate`

| Campo | Valor |
|---|---|
| Tipo | skill |
| Finalidade | Consolidar evidência antes de declarar conclusão |
| Quando utilizar | Verificação obrigatória, várias fontes, risco médio ou alto |
| Como acionar | Nome no prompt, ou antes de entregar |
| Caminho | `.agents/skills/quality-gate/SKILL.md` |
| Origem | Consolidação autoral; não há homônimo externo |
| Adaptações | Mantida a versão atual do núcleo |
| Limitações | Não instala ferramenta; não executado não é aprovado |

### `project-health-check`

| Campo | Valor |
|---|---|
| Tipo | skill |
| Finalidade | Diagnosticar projeto existente e propor roadmap priorizado, sem modificar a aplicação |
| Quando utilizar | Pedido explícito de diagnóstico técnico abrangente, auditoria de saúde ou avaliação de projeto existente |
| Como acionar | Nome no prompt, ou pedido explícito de diagnóstico de projeto existente |
| Caminho | `.agents/skills/project-health-check/SKILL.md` |
| Origem | Contribuição autoral. A abordagem de evidência, calibração e priorização referencia `cli-tool/components/skills/development/technical-debt-auditor/SKILL.md`, sem instalação e sem cópia substancial |
| Adaptações | Severidade P0–P3; esforço pequeno, médio ou grande; saída na conversa; sem score 0–100 |
| Limitações | Não carrega o catálogo inteiro; não delega todos os agents; não cria nem atualiza `TAREFA_ATUAL.md`, handoff ou relatório sem autorização; não instala `technical-debt-auditor` nem `deployment-procedures`; description não garante seletividade; não comprova eficácia do diagnóstico |

### `session-handoff`

| Campo | Valor |
|---|---|
| Tipo | skill |
| Finalidade | Passagem entre sessões apontando para a tarefa |
| Quando utilizar | Pausa real, troca de sessão, pedido explícito |
| Como acionar | Somente manual, menu `/` ou pedido explícito |
| Caminho | `.agents/skills/session-handoff/SKILL.md` |
| Origem | `cli-tool/components/skills/enterprise-communication/session-handoff/` |
| Adaptações | Mantida a adaptação atual: manual, `docs/handoffs/`, sem scripts |
| Limitações | `disable-model-invocation: true`; não substitui a tarefa |

### `architecture`

| Campo | Valor |
|---|---|
| Tipo | skill |
| Finalidade | Decisão arquitetural, trade-off e ADR |
| Quando utilizar | Duas alternativas reais ou decisão difícil de reverter |
| Como acionar | Nome no prompt, ou pedido de desenho/arquitetura |
| Caminho | `.agents/skills/architecture/` |
| Origem | `cli-tool/components/skills/development/architecture/` |
| Adaptações | Cópia integral |
| Limitações | `allowed-tools` não é barreira técnica; leitura seletiva das referências |

### `database-design`

| Campo | Valor |
|---|---|
| Tipo | skill |
| Finalidade | Schema, índice de desenho, migration e escolha de banco |
| Quando utilizar | Tabela, constraint, relacionamento, migration |
| Como acionar | Nome no prompt, ou tarefa de persistência |
| Caminho | `.agents/skills/database-design/` |
| Origem | `cli-tool/components/skills/development/database-design/` |
| Adaptações | Pasta copiada sem `scripts/schema_validator.py`; o `SKILL.md` não exige o script |
| Limitações | Não presume PostgreSQL; não executar script externo |

### `api-patterns`

| Campo | Valor |
|---|---|
| Tipo | skill |
| Finalidade | Estilo, contrato, erro, paginação, versão e auth de API |
| Quando utilizar | Endpoint, payload público, evento, webhook, versionamento |
| Como acionar | Nome no prompt, ou tarefa de contrato |
| Caminho | `.agents/skills/api-patterns/` |
| Origem | `cli-tool/components/skills/development/api-patterns/` |
| Adaptações | Removida a seção e o script `api_validator.py`; `security-testing.md` fica como mapa de risco, sem teste ofensivo |
| Limitações | Não torna REST obrigatório |

### `code-reviewer`

| Campo | Valor |
|---|---|
| Tipo | skill |
| Finalidade | Revisão pelo diff, com cenário e severidade |
| Quando utilizar | Pedido de review, ou risco médio/alto após mudança |
| Como acionar | Nome no prompt, ou “revise este diff” |
| Caminho | `.agents/skills/code-reviewer/` |
| Origem | `cli-tool/components/skills/development/code-reviewer/` |
| Adaptações | Cópia integral |
| Limitações | Description em tom “MUST”; não substitui o agent homônimo quando a revisão for delegada |

### `systematic-debugging`

| Campo | Valor |
|---|---|
| Tipo | skill |
| Finalidade | Causa raiz em quatro fases |
| Quando utilizar | Bug, teste vermelho, CI quebrado, comportamento inesperado |
| Como acionar | Nome no prompt, ou relato de falha |
| Caminho | `.agents/skills/systematic-debugging/` |
| Origem | `cli-tool/components/skills/development/systematic-debugging/` |
| Adaptações | Caminho do exemplo de `find-polluter.sh` atualizado para `.agents/skills/` |
| Limitações | O script não é obrigatório e não deve ser executado sem necessidade |

### `python-testing-patterns`

| Campo | Valor |
|---|---|
| Tipo | skill |
| Finalidade | Testes Python com pytest, fixtures e integração |
| Quando utilizar | Escrever ou corrigir teste Python |
| Como acionar | Nome no prompt, ou tarefa de teste Python |
| Caminho | `.agents/skills/python-testing-patterns/` |
| Origem | `cli-tool/components/skills/development/python-testing-patterns/` |
| Adaptações | Cópia integral |
| Limitações | Pasta comunitária sem `LICENSE` próprio; coberta pelo MIT geral com aviso |

### `javascript-testing-patterns`

| Campo | Valor |
|---|---|
| Tipo | skill |
| Finalidade | Testes JavaScript/TypeScript e React |
| Quando utilizar | Escrever ou corrigir teste JS/TS |
| Como acionar | Nome no prompt, ou tarefa de teste frontend/API JS |
| Caminho | `.agents/skills/javascript-testing-patterns/` |
| Origem | `cli-tool/components/skills/development/javascript-testing-patterns/` |
| Adaptações | Cópia integral |
| Limitações | Pasta comunitária sem `LICENSE` próprio; coberta pelo MIT geral com aviso |

### `security-best-practices`

| Campo | Valor |
|---|---|
| Tipo | skill |
| Finalidade | Código seguro por linguagem e framework |
| Quando utilizar | Auth, input, endpoint, dado sensível, pedido explícito de prática segura |
| Como acionar | Nome no prompt; superfície sensível aplica segurança mesmo se o gatilho falhar |
| Caminho | `.agents/skills/security-best-practices/` |
| Origem | `cli-tool/components/skills/security/security-best-practices/` |
| Adaptações | Cópia integral, com `LICENSE.txt` |
| Limitações | Apache-2.0; apêndice da origem permanece sem copyright preenchido; só linguagens suportadas |

### `vulnerability-scanner`

| Campo | Valor |
|---|---|
| Tipo | skill |
| Finalidade | Revisão defensiva, inclusive agentes, RAG e MCP |
| Quando utilizar | Pedido de auditoria, scan ou revisão de segurança antes de entregar |
| Como acionar | Nome no prompt, ou pedido de security review |
| Caminho | `.agents/skills/vulnerability-scanner/` |
| Origem | `cli-tool/components/skills/security/vulnerability-scanner/` |
| Adaptações | Cópia integral |
| Limitações | Sem `LICENSE` na pasta; não executar exploração ofensiva |

### `security-threat-model`

| Campo | Valor |
|---|---|
| Tipo | skill |
| Finalidade | Threat model ancorado no repositório |
| Quando utilizar | Pedido explícito de threat model |
| Como acionar | Nome no prompt |
| Caminho | `.agents/skills/security-threat-model/` |
| Origem | `cli-tool/components/skills/security/security-threat-model/` |
| Adaptações | Cópia integral, com `LICENSE.txt` |
| Limitações | Grava `<nome>-threat-model.md`; `agents/openai.yaml` é residual; Apache-2.0; apêndice da origem permanece sem copyright preenchido |

### `frontend-design`

| Campo | Valor |
|---|---|
| Tipo | skill |
| Finalidade | Direção visual e plano antes do código de UI |
| Quando utilizar | Tela, layout, componente visual |
| Como acionar | Nome no prompt, ou pedido de interface |
| Caminho | `.agents/skills/frontend-design/` |
| Origem | `cli-tool/components/skills/creative-design/frontend-design/` |
| Adaptações | Cópia integral, com `LICENSE.txt` |
| Limitações | Texto enviesa identidade distinta; Apache-2.0; `LICENSE.txt` da origem sem apêndice de copyright |

### `accessibility`

| Campo | Valor |
|---|---|
| Tipo | skill |
| Finalidade | Semântica, teclado, nome acessível, WCAG 2.1 |
| Quando utilizar | Componente interativo, formulário, foco, pedido de a11y |
| Como acionar | Nome no prompt, ou tarefa de interface |
| Caminho | `.agents/skills/accessibility/` |
| Origem | `cli-tool/components/skills/development/accessibility/` |
| Adaptações | Removidos `npx lighthouse` e `npm install -g`; usar só ferramenta já existente. Removida a referência local a `web-quality-audit`, skill ausente neste catálogo |
| Limitações | Permanece WCAG 2.1 do original; `web-quality-audit` não está instalada |

### `performance-profiling`

| Campo | Valor |
|---|---|
| Tipo | skill |
| Finalidade | Medir, analisar e otimizar |
| Quando utilizar | Lentidão, custo, pedido de profiling |
| Como acionar | Nome no prompt |
| Caminho | `.agents/skills/performance-profiling/` |
| Origem | `cli-tool/components/skills/development/performance-profiling/` |
| Adaptações | Script Lighthouse não copiado; usar só ferramenta já existente |
| Limitações | Não instalar Lighthouse |

### `postgres-best-practices`

| Campo | Valor |
|---|---|
| Tipo | skill |
| Finalidade | Regras Postgres sob demanda |
| Quando utilizar | Query, índice, RLS ou schema Postgres |
| Como acionar | Nome no prompt, somente se o projeto usar Postgres |
| Caminho | `.agents/skills/postgres-best-practices/` |
| Origem | `cli-tool/components/skills/development/postgres-best-practices/` |
| Adaptações | `AGENTS.md` compilado não copiado; a skill segue pelas `rules/` |
| Limitações | Específica de Postgres; o harness permanece agnóstico |

## Agents

### `architect-reviewer`

| Campo | Valor |
|---|---|
| Tipo | agent |
| Finalidade | Revisão arquitetural |
| Quando utilizar | Decisão de desenho relevante, após proposta ou antes de mudança difícil de reverter |
| Como acionar | Pedir delegação explícita com escopo e documentos |
| Caminho | `.cursor/agents/architect-reviewer.md` |
| Origem | `cli-tool/components/agents/development-tools/architect-reviewer.md` |
| Adaptações | Instrução explícita para não modificar artefatos na revisão |
| Limitações | Isolamento não comprovado; `tools` não é barreira técnica; não usar em tarefa simples |

### `code-reviewer`

| Campo | Valor |
|---|---|
| Tipo | agent |
| Finalidade | Revisão de código |
| Quando utilizar | Review especializado sob demanda, distinto da skill homônima no agente principal |
| Como acionar | Pedir delegação explícita com o diff e o que não alterar |
| Caminho | `.cursor/agents/code-reviewer.md` |
| Origem | `cli-tool/components/agents/development-tools/code-reviewer.md` |
| Adaptações | Instrução explícita para não modificar código; preferir `AGENTS.md` se `CLAUDE.md` não existir. Escopo do diff cobre staged, unstaged, arquivos novos e o intervalo pedido, sem presumir `HEAD~1`. Segredo identificado por caminho e linha, sem imprimir valor. `npm audit`, `pip-audit` e `cargo audit` só com autorização |
| Limitações | Original declara Write/Edit/Bash; isolamento não comprovado; conferir o diff |

### `test-runner`

| Campo | Valor |
|---|---|
| Tipo | agent |
| Finalidade | Executar a suíte já configurada e diagnosticar falhas |
| Quando utilizar | Pedido explícito de execução/análise de testes |
| Como acionar | Pedir delegação com o comando ou o recorte da suíte |
| Caminho | `.cursor/agents/test-runner.md` |
| Origem | `cli-tool/components/agents/development-team/test-runner.md` |
| Adaptações | Removido `model: sonnet`; instrução para não editar código nem instalar dependência. Antes de integração ou E2E, confirmar ambiente de teste; sem banco de produção nem dado real; bloqueio se a segurança do ambiente não puder ser confirmada. Removida a afirmação de que o agent não tem `Write`/`Edit` |
| Limitações | Não instala ferramenta; o agente principal continua responsável pela evidência; `tools` não é barreira técnica |

### `se-security-reviewer`

| Campo | Valor |
|---|---|
| Tipo | agent |
| Finalidade | Auditoria de segurança de código |
| Quando utilizar | Superfície sensível, auth, dado pessoal, pedido de security review |
| Como acionar | Pedir delegação explícita com escopo e proibição de alteração |
| Caminho | `.cursor/agents/se-security-reviewer.md` |
| Origem | `cli-tool/components/agents/security/se-security-reviewer.md` |
| Adaptações | Instrução para não modificar código. Achados na conversa por padrão; relatório em arquivo somente quando autorizado |
| Limitações | Original declara edição; isolamento não comprovado; `security-auditor` não foi instalado |

## Fora deste catálogo

- `observability-engineer`: licença não confirmada.
- `langgraph`: Apache-2.0 declarado, sem `LICENSE` na pasta.
- `fastapi-pro` e `nextjs-app-router-patterns`: licença comunitária não confirmada; o harness permanece agnóstico e usa Context7 mais o código do projeto.
- `security-auditor`: auditoria ampla de compliance, menos adequada que `se-security-reviewer` para revisão de código.
- `technical-debt-auditor`: referência de método para `project-health-check`; não instalada nesta versão.
- `deployment-procedures`: não instalada nesta versão. Infraestrutura é lida dos arquivos existentes.
- Command `project-health-check`: não adotado. Mede entrega e time e depende de sintaxe de command.
