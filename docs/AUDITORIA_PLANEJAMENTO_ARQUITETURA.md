# Auditoria de componentes de planejamento e arquitetura de software

**Fase:** 0.3.2  
**Data:** 22 de dezembro de 2026  
**Repositório principal:** `/home/vipires/projetos/cursor_code`  
**Repositório de referência (somente consulta):** `/home/vipires/projetos/claude-code-templates`  
**Commit analisado:** `51690ba21b6836720b2943f916703c399cfc338e` (`51690ba2`)  
**Assunto do commit:** `release: 1.35.0 with --ade (Rex plugins) (#2255)`  
**Estado do repositório de referência:** árvore limpa após a consulta.

Nenhum componente foi instalado, copiado ou executado. O repositório externo não foi modificado. A Fase 0.3.3 não foi iniciada.

Antecedentes lidos: `docs/AUDITORIA_GROK_BUILD.md`, `docs/VALIDACAO_GROK_BUILD.md`, `docs/AUDITORIA_CONTEXT_ENGINEERING.md`, `CHANGELOG.md`.

---

## 1. Resumo executivo

O catálogo de referência tem dezenas de skills, agents e commands com “architecture”, “architect”, “ADR”, “API” ou “database” no nome. A maior parte é persona genérica, checklist inflado, command Claude com `` !`cmd` ``, ou material preso a uma stack.

O Cursor Code precisa de poucas peças, proporcionais ao risco da tarefa:

1. Esclarecer requisitos e critérios de aceitação **antes** de implementar, sem gerar um PRD de 100 pontos em toda feature.
2. Um framework curto de decisão arquitetural, com leitura seletiva e ADR só quando a decisão for significativa.
3. Conhecimento sob demanda para banco, migrations e contratos de API.
4. **Um** subagent de revisão arquitetural, somente leitura, acionado só em tarefas complexas ou de alto impacto.
5. Aprovação humana quando a decisão for irreversível ou cruzar autenticação, dados, contrato público ou integração.

Nenhum artefato externo entra sem adaptação. A Fase 0.3.1 já reservou planejamento de tarefa e handoff; esta auditoria **não** recomenda novas skills que só planejem ou só façam handoff.

| Classificação | Papel |
|---|---|
| ADOTAR | 0 |
| ADAPTAR | `architecture`, `architecture-decision-records`, `requirements-clarity`, `database-design`, `api-patterns`, agent `architect-reviewer` (`development-tools`) |
| ADIAR | DDD, C4, migrations detalhadas, integrações/webhooks, skills de stack (FastAPI, LangGraph, MCP), `code-architect` |
| DESCARTAR | duplicatas, commands Claude, agents com description enorme, scripts de “senior architect”, microservices como padrão, guidelines Node de 133 KB |

Revisão arquitetural **não** é padrão para toda tarefa. Typo, ajuste local e bug com reprodução clara seguem sem subagent de arquitetura.

---

## 2. Commit analisado

| Campo | Valor |
|---|---|
| Caminho | `/home/vipires/projetos/claude-code-templates` |
| HEAD | `51690ba21b6836720b2943f916703c399cfc338e` |
| Abreviação | `51690ba2` |
| Mensagem | `release: 1.35.0 with --ade (Rex plugins) (#2255)` |
| Data | 22 de dezembro de 2026, 16:49:27 -0500 |
| Licença do repositório | MIT, Copyright (c) 2025 Daniel (San) Ávila |

Licenças específicas observadas nesta fase:

| Componente | Licença | Atribuição |
|---|---|---|
| Maioria em `cli-tool/components/` | MIT do repositório | Manter aviso MIT se houver cópia substancial |
| `database-schema-designer` | `license: MIT` no frontmatter | MIT |
| `langgraph` | metadata `vibeship-spawner-skills (Apache 2.0)` | Apache-2.0 se o texto for reutilizado |
| `qa-write-spec` | só `source.json`; Apache-2.0; `IvanRublev/qa-signoff` @ `f78662282c9abbd43b98c60a976258a5edf089a8` | SKILL.md ausente no source tree |
| `mcp-builder` | `LICENSE.txt` próprio (11 345 bytes) | Fora do recorte de adoção desta fase |

O HEAD é o mesmo da Fase 0.3.1. Não houve `git pull` nem alteração no repositório de referência.

---

## 3. Metodologia

1. Leitura dos relatórios das fases 0.1, 0.2 e 0.3.1 e do `CHANGELOG.md`.
2. Confirmação do HEAD do repositório de referência.
3. Consulta ao Context7, biblioteca `/xai-org/grok-build`, sobre skills, subagents, rules e `AGENTS.md`.
4. Busca seletiva em `cli-tool/components/` por nomes e categorias: architecture, architect, ADR, design, database, API, requirements, specification, DDD, migration, FastAPI, LangGraph, webhook, MCP.
5. Leitura direcionada de `SKILL.md`, agents, commands e trechos de referência. Scripts foram lidos; nenhum foi executado.
6. Classificação contra a arquitetura aprovada, a validação empírica da IDE e a recomendação da Fase 0.3.1 de não duplicar planejamento/handoff.

Classificações: **ADOTAR**, **ADAPTAR**, **ADIAR**, **DESCARTAR**. Impacto de contexto é qualitativo (tamanho em disco, gatilho, sobreposição). Não é medição de tokens.

Compatibilidade com a IDE (Fase 0.2):

- Skills em `.agents/skills/`; corpo lido quando a skill se aplica.
- Agents em `.cursor/agents/`; delegação observada.
- Rules em `.cursor/rules/*.mdc`.
- `AGENTS.md` da raiz carregado; aninhado não carregou.
- Subagent nativo `explore` isola pesquisa. A CLI documenta também um tipo `plan`; nesta IDE a lista nativa observada foi `generalPurpose`, `explore`, `cursor-guide`, `ci-investigator`, `bugbot`, `security-review`, `best-of-n-runner`. Não se assume `plan` nativo na IDE.

A documentação Context7 descreve sobretudo a CLI. Onde CLI e IDE divergem, prevalece a Fase 0.2. A CLI cita descoberta de agents em `.grok/agents/`; a IDE descobriu `.cursor/agents/` e `.grok/agents/`. O layout aprovado usa `.cursor/agents/`.

---

## 4. Inventário dos componentes encontrados

Caminhos relativos a `cli-tool/components/`. Tamanhos em bytes.

### 4.1 Skills de arquitetura e desenho

| Nome | Caminho | SKILL.md | Árvore | Classe |
|---|---|---|---|---|
| architecture | `skills/development/architecture/` | 1 759 | 12 304 | ADAPTAR |
| architecture-decision-records | `skills/development/architecture-decision-records/SKILL.md` | 13 008 | 13 008 | ADAPTAR |
| architecture-patterns | `skills/development/architecture-patterns/` | 1 947 | 16 376 | ADIAR |
| software-architecture | `skills/development/software-architecture/SKILL.md` | 3 535 | 3 535 | DESCARTAR |
| senior-architect | `skills/development/senior-architect/` | 4 654 | 18 989 | DESCARTAR |
| domain-driven-design | `skills/development/domain-driven-design/` | 2 509 | 3 124 | ADIAR |
| backend-architect (skill) | `skills/development/backend-architect/SKILL.md` | 18 599 | 18 599 | DESCARTAR |
| microservices-patterns | `skills/development/microservices-patterns/` | 1 390 | 19 397 | DESCARTAR |
| backend-dev-guidelines | `skills/development/backend-dev-guidelines/` | 8 159 | 133 727 | DESCARTAR |
| senior-backend | `skills/development/senior-backend/` | 4 541 | 18 795 | DESCARTAR |
| senior-fullstack | `skills/development/senior-fullstack/` | 4 495 | 18 790 | DESCARTAR |
| kubernetes-architect | `skills/development/kubernetes-architect/SKILL.md` | 9 918 | 9 918 | DESCARTAR |
| c4-architecture | `skills/creative-design/c4-architecture/` | — | — | ADIAR |
| mermaid-diagram-specialist | `skills/development/mermaid-diagram-specialist/SKILL.md` | 15 297 | 15 297 | ADIAR |
| cto-advisor | `skills/business-marketing/cto-advisor/` | — | inclui ADR de negócio | DESCARTAR |

### 4.2 Requisitos, API, dados, integrações

| Nome | Caminho | Tamanho | Classe |
|---|---|---|---|
| requirements-clarity | `skills/productivity/requirements-clarity/` | SKILL.md 9 314; README 9 297 | ADAPTAR |
| api-patterns | `skills/development/api-patterns/` | SKILL.md 2 435; árvore 20 556 | ADAPTAR |
| api-design-principles | `skills/development/api-design-principles/` | SKILL.md 1 490; árvore 40 292 | DESCARTAR (duplicata mais pesada) |
| database-design | `skills/development/database-design/` | SKILL.md 1 527; árvore 13 181 | ADAPTAR |
| database-schema-designer | `skills/development/database-schema-designer/` | SKILL.md 17 636 | ADIAR |
| database-migration | `skills/database/database-migration/SKILL.md` | 11 085 | ADIAR |
| api-integration-specialist | `skills/development/api-integration-specialist/SKILL.md` | 8 925 | ADIAR |
| frontend-to-backend-requirements | `skills/enterprise-communication/frontend-to-backend-requirements/` | SKILL.md 5 663 | DESCARTAR |
| fastapi-pro | `skills/development/fastapi-pro/SKILL.md` | 6 452 | ADIAR |
| fastapi-endpoint | `skills/web-development/fastapi-endpoint/SKILL.md` | 15 536 | ADIAR |
| langgraph | `skills/ai-research/langgraph/SKILL.md` | 7 419 | ADIAR |
| mcp-builder | `skills/development/mcp-builder/` | SKILL.md 9 092; árvore grande | ADIAR |
| qa-write-spec | `skills/development/qa-write-spec/source.json` | 182 | DESCARTAR |
| subagent-driven-development | `skills/development/subagent-driven-development/` | SKILL.md 9 809 | DESCARTAR |

### 4.3 Agents

| Nome | Caminho | Bytes | Classe |
|---|---|---|---|
| architect-reviewer | `agents/development-tools/architect-reviewer.md` | 11 618 | ADAPTAR |
| architect-reviewer | `agents/expert-advisors/architect-review.md` | 3 392 | DESCARTAR (mesmo `name`) |
| code-architect | `agents/development-team/code-architect.md` | 6 411 | ADIAR |
| backend-architect | `agents/development-team/backend-architect.md` | 5 121 | DESCARTAR |
| adr-generator | `agents/data-ai/adr-generator.md` | 11 550 | DESCARTAR |
| sdd-spec-writer | `agents/development-team/sdd-spec-writer.md` | 3 397 | ADIAR |
| specification | `agents/expert-advisors/specification.md` | 5 937 | DESCARTAR |
| se-system-architecture-reviewer | `agents/data-ai/se-system-architecture-reviewer.md` | 4 358 | DESCARTAR |
| database-architect | `agents/database/database-architect.md` | 13 326 | DESCARTAR |
| schema-migration-specialist | `agents/database/schema-migration-specialist.md` | 22 555 | ADIAR |
| api-architect | `agents/api-graphql/api-architect.md` | 12 933 | DESCARTAR |
| llm-architect | `agents/ai-specialists/llm-architect.md` | 20 788 | ADIAR |
| mcp-server-architect | `agents/mcp-dev-team/mcp-server-architect.md` | 4 802 | ADIAR |
| nextjs-architecture-expert | `agents/web-tools/nextjs-architecture-expert.md` | — | DESCARTAR |
| architecture-modernizer | `agents/modernization/architecture-modernizer.md` | — | DESCARTAR |
| microservices-architect | `agents/devops-infrastructure/microservices-architect.md` | — | DESCARTAR |
| diagram-architect | `agents/documentation/diagram-architect.md` | — | ADIAR |

### 4.4 Commands

| Nome | Caminho | Bytes | Classe |
|---|---|---|---|
| architecture-review | `commands/team/architecture-review.md` | 2 451 | DESCARTAR |
| architecture-scenario-explorer | `commands/utilities/architecture-scenario-explorer.md` | 15 803 | DESCARTAR |
| create-architecture-documentation | `commands/documentation/create-architecture-documentation.md` | 4 423 | DESCARTAR |
| design-database-schema | `commands/setup/design-database-schema.md` | 1 721 | DESCARTAR |
| create-database-migrations | `commands/setup/create-database-migrations.md` | 1 638 | DESCARTAR |

Duplicatas relevantes: dois agents com `name: architect-reviewer`; skill `backend-architect` e agent `backend-architect`; `api-patterns` e `api-design-principles`; `database-design` e `database-schema-designer`; `architecture`, `architecture-patterns` e `software-architecture`.

Os skills de planejamento e handoff da Fase 0.3.1 (`concise-planning`, `planning-with-files`, `ai-maestro/planning`, `session-handoff`) não foram reclassificados aqui.

---

## 5. Análise individual

Impacto de contexto: B baixo, M médio, A alto. Qualitativo.

### 5.1 architecture — ADAPTAR

- **Tipo:** skill + cinco arquivos de leitura seletiva.
- **Finalidade:** requisitos → trade-offs → ADR. Princípio explícito de simplicidade.
- **Frontmatter:** `name`, `description`, `allowed-tools: Read, Glob, Grep`.
- **Dependências / scripts:** nenhum. Referências `@[skills/database-design]`, `@[skills/api-patterns]`, `@[skills/deployment-procedures]`.
- **Compatibilidade:** alta. Leitura seletiva combina com economia de contexto. `allowed-tools` Claude deve sair ou ser reescrito.
- **Licença:** MIT do repositório.
- **Impacto:** B se só o `SKILL.md` for lido; M se todos os anexos entrarem juntos.
- **Qualidade:** boa no núcleo; `trade-off-analysis.md` traz template ADR enxuto e storage `docs/architecture/`.
- **Overengineering:** baixo; o texto manda começar simples.
- **Sobreposição:** `architecture-decision-records`, `architecture-patterns`, planejamento da Fase 0.3.1.
- **Adaptação:** skill sob demanda; ADR em `docs/DECISOES.md` ou `docs/adr/` curto; não duplicar o plano em `TAREFA_ATUAL.md`; aprovação humana antes de gravar decisão significativa.
- **Benefício:** cobre alternativas, trade-offs e registro de decisão sem persona de 18 KB.
- **Justificativa:** é o melhor núcleo de decisão do catálogo; precisa de caminhos do Cursor Code e de integração com o arquivo único de tarefa.

### 5.2 architecture-decision-records — ADAPTAR

- **Tipo:** skill, um arquivo de 13 008 bytes.
- **Finalidade:** ciclo de vida de ADR, quando escrever, cinco templates (MADR, leve, Y-statement, depreciação, RFC).
- **Frontmatter:** `name`, `description`, `metadata.risk/source/date_added`.
- **Quando não usar:** patch, manutenção, detalhe de implementação. Isso é proporcional.
- **Impacto:** M/A se o arquivo inteiro, com exemplos longos, for carregado.
- **Qualidade:** alta no critério “quando escrever ADR”; excesso de templates.
- **Sobreposição:** `architecture/trade-off-analysis.md`, agent `adr-generator`.
- **Adaptação:** um template leve em `templates/`; exemplos longos ficam de fora; decisões do Cursor Code em `docs/DECISOES.md`.
- **Justificativa:** o critério de quando registrar é útil; o volume e os cinco formatos não.

### 5.3 requirements-clarity — ADAPTAR

- **Tipo:** skill, 9 314 bytes + README quase igual.
- **Finalidade:** clarificar requisito vago antes de implementar; critérios de aceitação; fora de escopo.
- **Frontmatter:** `name`, `description` com YAGNI/KISS e limiar “>2 days”.
- **Não ativa** quando há path, snippet ou bug com reprodução. Bom.
- **Problemas:** score 0–100 até ≥ 90; PRD completo em `./docs/prds/`; pode bloquear demais; duplica planejamento.
- **Impacto:** M. O PRD replica plano, riscos e fases.
- **Adaptação:** poucas perguntas; gravar requisitos e aceitação em `docs/trabalho/TAREFA_ATUAL.md`; sem score; sem `docs/prds/`; aprovação humana se o escopo mudar de forma significativa.
- **Justificativa:** a capacidade 1 e 10 desta fase dependem disso; o ritual de PRD é desproporcional.

### 5.4 database-design — ADAPTAR

- **Tipo:** skill + arquivos seletivos + `scripts/schema_validator.py` (5 375 bytes, não executado).
- **Finalidade:** escolha de banco, schema, índice, ORM, migration segura.
- **Frontmatter:** `allowed-tools` Claude.
- **Pontos fortes:** leitura seletiva; “não defaultar PostgreSQL”; `migrations.md` com expand/contract, rollback e `CREATE INDEX CONCURRENTLY`.
- **Limites:** ORM citados são Drizzle/Prisma/Kysely; SQLAlchemy/Alembic não aparecem. Isso é aceitável se o framework for agnóstico e a skill mandar seguir o ORM do projeto.
- **Impacto:** B/M.
- **Adaptação:** remover script na primeira versão; incluir o fluxo de migration do repositório alvo (Alembic só se o projeto o usar); impacto em authz quando o schema tiver dado sensível.
- **Justificativa:** cobre capacidades 7 e 11 sem impor stack.

### 5.5 api-patterns — ADAPTAR

- **Tipo:** skill + mapa de arquivos (REST, auth, versionamento, paginação, OpenAPI). Árvore 20 556 bytes. Há `scripts/api_validator.py` (não executado).
- **Frontmatter:** `allowed-tools` Claude.
- **Finalidade:** escolher estilo de API e contratos.
- **Sobreposição:** `api-design-principles` (playbook 13 019 bytes + GraphQL 9 005).
- **Adaptação:** skill sob demanda; ler só o arquivo do mapa; contratos e authz no desenho; idempotência em mutações retentáveis; sem script agora.
- **Justificativa:** o mapa seletivo é melhor que um playbook único. Preferível a `api-design-principles`.

### 5.6 architect-reviewer (`development-tools`) — ADAPTAR

- **Tipo:** agent, 11 618 bytes.
- **Finalidade:** revisão macro, somente leitura, antes de refactor grande, troca de stack ou mudança de fronteira.
- **Frontmatter:** `name`, `description` longa com três `<example>`, `tools: Read, Grep, Glob`.
- **Qualidade:** a melhor do conjunto. Checklist concreto: contratos, versionamento, paginação, idempotência, authn/authz, consistência, débito, ADR, C4, fitness functions. Pede para não inventar números. Veredito Proceed / Proceed with changes / Revisit. DRY versus YAGNI. Reversibilidade.
- **Problemas:** description enorme entra na lista de delegação; `Use PROACTIVELY`; tools com nomes Claude; assume microservices e Well-Architected com frequência.
- **Compatibilidade:** agents `.cursor/agents/` foram descobertos. Tools precisam dos nomes da IDE. Somente leitura combina com `permissionMode: plan` da CLI; isso não foi revalidado empiricamente nesta IDE.
- **Impacto:** A se a description permanecer; M depois de enxugar.
- **Adaptação:** description curta; acionamento só pelos critérios da seção 11; saída resumida para o pai; achados em `TAREFA_ATUAL.md`; sem editar código; aprovação humana se o veredito não for Proceed.
- **Justificativa:** um subagent especializado faz sentido para isolar a revisão; este é o único agent do catálogo com profundidade e contenção suficientes para adaptar.

### 5.7 Componentes ADIAR

| Componente | Motivo do adiamento |
|---|---|
| `domain-driven-design` | Viability check é bom (não usar DDD em CRUD simples). Encaminha para `@ddd-strategic-design` e outras skills **inexistentes** neste commit. Full DDD é overengineering para o estágio atual. |
| `architecture-patterns` | Clean/Hexagonal/DDD úteis depois; playbook 14 429 bytes; cita DBOS e event sourcing. |
| `database-schema-designer` | SKILL.md 17 636 bytes; sobrepõe `database-design`. |
| `database-migration` | 11 085 bytes; ORMs JS; útil quando houver migrations reais. |
| `schema-migration-specialist` | Conteúdo forte (expand/backfill, Alembic citado), mas 22 555 bytes e description com exemplos longos. |
| `api-integration-specialist` | Webhooks, retry, idempotência; exemplos JavaScript. Entra quando o framework tiver skill de integração. |
| `c4-architecture` / `mermaid-diagram-specialist` / `diagram-architect` | Documentação visual; não é pré-requisito da primeira revisão. |
| `code-architect` | Blueprint de feature em codebase existente é útil; description longa; `model: sonnet`; tools `TaskCreate`; manda decidir sozinho, o que conflita com aprovação humana. Reavaliar depois do agent de revisão. |
| `sdd-spec-writer` | Spec executável; depende de hooks `plan-gate` / `.spec.md`. |
| `fastapi-pro`, `fastapi-endpoint` | Stack Python/FastAPI. O framework não pode depender disso. Consulta futura via Context7 no projeto alvo. |
| `langgraph` | Stack de agentes. Apache-2.0. Não é núcleo do Cursor Code. |
| `mcp-builder`, `mcp-server-architect` | Fase posterior de MCP. |
| `llm-architect` | 20 788 bytes; arquitetura de produto LLM, não do framework. |
| `react-best-practices` e agents Next/Angular/Java | Stack-specific. |

### 5.8 Componentes DESCARTAR (análise resumida)

**software-architecture.** Description dispara em “qualquer desenvolvimento”. Impõe arrow functions, npm, Auth0/Supabase, Redux. Mistura estilo JS com DDD. Não serve a um framework agnóstico.

**senior-architect / senior-backend / senior-fullstack.** Scripts Python (~3 KB cada) são scaffolding genérico (`Running ProjectArchitect`). Não foram executados. Pouca profundidade arquitetural real.

**backend-architect (skill, 18 599 bytes).** Catálogo de Kafka, service mesh, HATEOAS, CQRS. Empurra sistemas distribuídos sem necessidade demonstrada.

**microservices-patterns, kubernetes-architect, agents de microservices/cloud/modernizer.** Complexidade desproporcional ao Cursor Code atual e a muitos projetos alvo.

**backend-dev-guidelines (133 727 bytes).** Guidelines Node/Express. Stack lock e custo de contexto alto.

**architecture-patterns já está em ADIAR;** `api-design-principles` é duplicata mais pesada de `api-patterns`.

**architect-reviewer (`expert-advisors`).** Mesmo `name` do agent de `development-tools`. Colisão de descoberta. Conteúdo mais raso (SOLID em PR). Manter no máximo um nome.

**backend-architect, database-architect, api-architect (agents).** Descriptions longas; sobrepõem skills seletivas; `backend-architect` pode escrever (`Write`, `Edit`, `Bash`).

**adr-generator.** 11 550 bytes; duplica a skill de ADR. A skill + template bastam.

**specification.** Tools de VS Code (`vscodeAPI`, `microsoft.docs.mcp`). Incompatível.

**se-system-architecture-reviewer.** Tools `codebase`, `edit/editFiles`. Well-Architected genérico.

**frontend-to-backend-requirements.** Grava só em `.claude/docs/ai/`; exige “No Chat Output”.

**qa-write-spec.** Só `source.json`.

**subagent-driven-development.** Despacha subagent por tarefa com duas revisões. Overengineering; a IDE já delega; conflita com “evitar delegações desnecessárias”.

**Commands** (`architecture-review`, `architecture-scenario-explorer`, `create-architecture-documentation`, `design-database-schema`, `create-database-migrations`). Sintaxe `$ARGUMENTS`, `@arquivo`, `` !`find` ``. A Fase 0.2 não validou commands Claude. Layout aprovado não usa commands como estrutura definitiva.

**cto-advisor.** ADR no contexto de negócio/CTO, não de implementação.

**nextjs-architecture-expert** e agents de linguagem. O framework deve permanecer independente de stack.

---

## 6. Matriz comparativa

| Componente | Tipo | Sob demanda | Stack lock | Risco de overengineering | Cobre revisão pré-implementação | Classe |
|---|---|---|---|---|---|---|
| architecture | skill | sim | não | baixo | parcial (decisão) | ADAPTAR |
| architecture-decision-records | skill | sim | não | médio (5 templates) | registro | ADAPTAR |
| requirements-clarity | skill | sim | não | médio (PRD/score) | requisitos | ADAPTAR |
| database-design | skill | sim | baixo | baixo | schema/migration | ADAPTAR |
| api-patterns | skill | sim | baixo (tRPC opcional) | baixo | contratos | ADAPTAR |
| architect-reviewer (dev-tools) | agent | delegação | baixo | médio se PROACTIVELY | sim | ADAPTAR |
| architecture-patterns | skill | sim | backend | médio | padrões | ADIAR |
| domain-driven-design | skill | sim | não | alto se full DDD | modelagem | ADIAR |
| database-migration | skill | sim | ORM JS | médio | migrations | ADIAR |
| api-integration-specialist | skill | sim | exemplos JS | médio | webhooks | ADIAR |
| code-architect | agent | PROACTIVELY | não | médio | desenho de feature | ADIAR |
| fastapi-pro / langgraph / mcp-builder | skill | sim | sim | médio | stack | ADIAR |
| software-architecture | skill | quase sempre | JS/npm | alto | não | DESCARTAR |
| senior-architect | skill | sim | lista de stacks | alto (scripts) | não | DESCARTAR |
| backend-architect skill | skill | sim | distribuído | alto | parcial | DESCARTAR |
| backend-dev-guidelines | skill | sim | Node | alto | não | DESCARTAR |
| architect-reviewer (expert) | agent | sim | não | baixo | raso | DESCARTAR |
| adr-generator | agent | sim | não | médio | registro | DESCARTAR |
| commands de architecture/DB | command | manual | Claude | médio | parcial | DESCARTAR |
| subagent-driven-development | skill | sim | não | alto | processo | DESCARTAR |

Aplicabilidade às stacks citadas na tarefa, sem torná-las obrigatórias:

| Stack | Cobertura no catálogo | Recomendação |
|---|---|---|
| Python / FastAPI / Pytest | `fastapi-pro`, `fastapi-endpoint` | ADIAR; no projeto alvo, Context7 + código existente |
| Next.js / React / TS | `nextjs-architecture-expert`, `react-best-practices` | ADIAR/DESCARTAR como dependência do framework |
| PostgreSQL / SQLAlchemy / Alembic | `database-design` genérico; Alembic em `schema-migration-specialist` | Adaptar `database-design`; Alembic só se o repo usar |
| Redis / Docker | pouco no recorte de arquitetura | Não criar skill agora |
| REST / webhooks | `api-patterns`; `api-integration-specialist` | Adaptar API; adiar integração |
| LangGraph / MCP | skills e agents próprios | ADIAR |

---

## 7. Mapa de sobreposição

```
Requisitos e aceitação
  requirements-clarity
  sdd-spec-writer / specification / qa-write-spec
  frontend-to-backend-requirements
  skill futura de planejamento (Fase 0.3.1)     <-- dono do arquivo de tarefa

Decisão e ADR
  architecture
  architecture-decision-records
  architecture/trade-off-analysis.md
  adr-generator
  docs/DECISOES.md                              <-- destino proposto

Revisão arquitetural
  architect-reviewer (dois agents, mesmo name)
  architecture-review (command)
  se-system-architecture-reviewer
  code-architect (desenha; não só revisa)
  security-review nativo da IDE                 <-- segurança profunda, outra fase

Padrões
  architecture-patterns / software-architecture / DDD / microservices-patterns

Dados
  database-design / database-schema-designer / database-migration
  schema-migration-specialist / commands de schema

API e integração
  api-patterns / api-design-principles / api-architect
  api-integration-specialist / backend-architect

Stack
  fastapi-* / langgraph / mcp-* / nextjs-* / backend-dev-guidelines

Planejamento e handoff (já auditados)
  concise-planning / planning-with-files / session-handoff
```

Sobreposição nativa:

| Necessidade | Já existe | Não duplicar com |
|---|---|---|
| Isolar pesquisa | subagent `explore` | vários agents explorer/architect |
| Revisão de segurança | `security-review` nativo | skill de arquitetura always-on |
| Docs de biblioteca | Context7 MCP | skills fastapi/langgraph no núcleo |
| Instruções permanentes | `AGENTS.md` curto | software-architecture com gatilho universal |

Divisão proposta de responsabilidades:

| Peça | Responsabilidade | Não faz |
|---|---|---|
| Skill de planejamento (0.3.1) | plano, progresso, arquivo da tarefa | ADR longo, revisão macro |
| Skill `requirements` adaptada | perguntas, escopo, aceitação | PRD paralelo |
| Skill `architecture` adaptada | alternativas, trade-offs, quando abrir ADR | implementar |
| Skills `database-design` / `api-patterns` | detalhe técnico sob demanda | revisão completa |
| Agent `architect-reviewer` adaptado | revisão somente leitura quando o critério disparar | planejar a sprint, handoff |
| Skill de handoff (0.3.1) | passagem de sessão | redesenhar arquitetura |
| `docs/DECISOES.md` | decisões estáveis | diário da tarefa |

---

## 8. Riscos e incompatibilidades

1. **Cópia literal.** `allowed-tools` Claude, `$ARGUMENTS`, `` !`cmd` ``, `.claude/docs/`, tools VS Code.
2. **Colisão `architect-reviewer`.** Dois agents com o mesmo `name`.
3. **Gatilho amplo.** `software-architecture` e vários agents com `Use PROACTIVELY` disparam revisão em tarefa simples.
4. **Description inflada.** O custo ocorre na lista de delegação, antes mesmo do spawn.
5. **Overengineering.** backend-architect, microservices, DDD, event sourcing e Kafka como default.
6. **Stack lock.** Guidelines Node, FastAPI, Next.js, LangGraph no núcleo do framework.
7. **DDD aponta para skills ausentes.** A skill não é executável como roteador.
8. **PRD + três arquivos de plano + ADR + spec.** Redundância com `TAREFA_ATUAL.md`.
9. **Scripts não executados.** `schema_validator.py`, `api_validator.py`, scripts “senior”. Qualquer script futuro exige revisão própria.
10. **Agent que escreve.** `backend-architect` e `schema-migration-specialist` têm Write/Edit/Bash. Revisão pré-implementação deve ser somente leitura.
11. **Aprovação humana.** `code-architect` manda “pick one approach and commit”. Decisão significativa precisa voltar ao usuário.
12. **`AGENTS.md` aninhado e rules CLI `*.md`.** Não usar como veículo da revisão; a IDE validou `.mdc` e `AGENTS.md` da raiz.
13. **Commands.** Não validados nesta IDE; fora do layout aprovado.
14. **Licenças.** MIT na maior parte; Apache-2.0 em `langgraph` e `qa-write-spec`.

---

## 9. Componentes recomendados

Nada será copiado nesta fase.

Depois da aprovação, adaptar **conhecimento** (skills) e **um** agent:

1. **Skill de arquitetura** — núcleo `architecture`, com leitura seletiva e princípio de simplicidade. Encaminha para ADR só se a decisão for significativa.
2. **Template ADR leve** — extrair o template curto de `architecture-decision-records` / `trade-off-analysis.md` para `templates/`. Destino: `docs/DECISOES.md`.
3. **Skill de requisitos** — núcleo `requirements-clarity`, sem score 90 e sem `docs/prds/`. Aceitação e fora de escopo entram no arquivo da tarefa.
4. **Skill de banco** — núcleo `database-design`, inclusive o arquivo curto de migrations. Sem default de PostgreSQL. Sem script na primeira versão.
5. **Skill de API** — núcleo `api-patterns`, leitura seletiva. Contratos, authn/authz, paginação, idempotência.
6. **Agent de revisão arquitetural** — núcleo `development-tools/architect-reviewer`, description curta, somente leitura, um único `name`.

Adiar: DDD, C4, migrations avançadas, webhooks, FastAPI, LangGraph, MCP, `code-architect`.

Descartar o restante inventariado na seção 4, salvo reavaliação futura com necessidade demonstrada.

Não criar skill nova que só “planeje a tarefa” ou só “faça handoff”.

---

## 10. Proposta de integração com Context Engineering

Nada disto será implementado agora. Encaixa na proposta da Fase 0.3.1.

```
Tarefa chega
  AGENTS.md (curto) já está no contexto
  Skill de planejamento grava/atualiza docs/trabalho/TAREFA_ATUAL.md

  Requisitos vagos?
    skill de requisitos -> perguntas mínimas -> aceitação no mesmo arquivo

  Critério de revisão arquitetural (seção 11) verdadeiro?
    não -> implementar de forma incremental
    sim -> delegar agent architect-reviewer (somente leitura)
           agent lê TAREFA_ATUAL.md, docs/DECISOES.md se existir,
           e só os módulos afetados
           devolve resumo + riscos + veredito
           pai registra riscos e decisão pendente em TAREFA_ATUAL.md
           se impacto significativo -> pedir aprovação humana
           se decisão estável -> ADR curto em docs/DECISOES.md

  Detalhe de schema ou contrato?
    skill database-design ou api-patterns, só o arquivo necessário

  Pausa
    skill de handoff aponta para TAREFA_ATUAL.md e ADRs citados
    não recopiar a revisão inteira
```

Onde vive cada conhecimento:

| Conhecimento | Veículo | Carga |
|---|---|---|
| Quando pedir revisão; ponteiros de docs | `AGENTS.md` | sempre, poucas linhas |
| Convenção permanente mínima | `.cursor/rules/*.mdc` | só se `AGENTS.md` não bastar |
| Procedimento de requisitos, ADR, schema, API | skills em `.agents/skills/` | sob demanda |
| Revisão macro isolada | agent em `.cursor/agents/` | só se o critério disparar |
| Decisões estáveis | `docs/DECISOES.md` | quando a tarefa tocar arquitetura |
| Plano e riscos da tarefa | `docs/trabalho/TAREFA_ATUAL.md` | no início e antes de decidir |
| Templates ADR / tarefa | `templates/` | quando a skill aplicar |

Rules permanentes **não** devem carregar checklist de microservices, DDD ou Well-Architected. Uma rule `alwaysApply` de arquitetura inflaria toda sessão, inclusive correção trivial.

O agent de arquitetura pode pré-carregar as skills de arquitetura/API/banco via campo `skills` documentado na CLI; isso **não** foi validado nesta IDE. Até haver teste, o agent deve **ler** os `SKILL.md` necessários, sem assumir pré-carga.

Pesquisa ampla de codebase: `explore` nativo ou o próprio agent de revisão, que já é somente leitura. Não criar um segundo agent só para “explorar arquitetura”.

---

## 11. Critérios de acionamento da revisão arquitetural

A revisão **não** é o padrão. O agente principal resolve a tarefa quando o impacto é local e reversível.

### 11.1 Não acionar

- Correção trivial, typo, texto, comentário.
- Bug com reprodução clara e mudança localizada.
- Ajuste em um único módulo, sem mudar contrato, schema, authn/authz ou integração.
- Tarefa já coberta por ADR aceito e pelo plano atual.
- Pedido só de explicação, sem mudança de desenho.

Nesses casos: no máximo a skill de planejamento, se a tarefa tiver vários passos.

### 11.2 Acionar a skill de arquitetura, sem subagent

- Há duas ou mais alternativas reais, mas o impacto fica num módulo.
- Precisa registrar um ADR pequeno.
- Precisa escolher índice, paginação ou formato de erro sem mudar fronteira de sistema.

### 11.3 Acionar o subagent de revisão

Qualquer um destes:

- Muda contrato público de API, evento ou webhook.
- Muda schema, migration, retenção ou dado pessoal.
- Toca autenticação, autorização, sessão ou segredo.
- Introduz concorrência, fila, retry, cache compartilhado ou exigência de idempotência.
- Atravessa módulos ou serviços, ou cria dependência nova relevante.
- Troca biblioteca/framework estrutural.
- Decisão difícil de reverter.
- Requisito ainda ambíguo **e** a implementação afetaria dados ou segurança.

### 11.4 Aprovação humana obrigatória

Além da revisão, pedir aprovação antes de implementar quando:

- a mudança for irreversível ou de rollback caro;
- houver perda ou migração de dados;
- houver mudança de authn/authz;
- houver quebra ou versionamento de contrato consumido por terceiros;
- o veredito da revisão for **Proceed with changes** ou **Revisit before proceeding**;
- o usuário ainda não tiver escolhido entre alternativas de impacto significativo.

### 11.5 Proporção

| Complexidade | Requisitos | Arquitetura | Subagent | Aprovação |
|---|---|---|---|---|
| Baixa | só se o pedido for vago | não | não | não, salvo regra do usuário |
| Média | aceitação no arquivo da tarefa | skill se houver alternativa | não | se mudar contrato interno relevante |
| Alta | sim | sim | sim | sim |

Delegação extra (segurança, performance) só se a revisão apontar risco fora do seu escopo. Não abrir três subagents por padrão.

---

## 12. Ordem sugerida de implementação

Somente após aprovação. A Fase 0.3.3 não começa agora.

1. Incluir em `AGENTS.md` (quando essa fase chegar) as regras curtas: revisão não é padrão; critérios da seção 11; aprovação humana.
2. Criar `templates/adr.md` leve e `docs/DECISOES.md` vazio ou só com decisões já aprovadas das fases 0.x.
3. Adaptar a skill de requisitos para gravar aceitação em `TAREFA_ATUAL.md`.
4. Adaptar a skill `architecture` e o template ADR.
5. Adaptar `database-design` e `api-patterns` como skills sob demanda, leitura seletiva.
6. Adaptar um único agent `architect-reviewer` em `.cursor/agents/`, description curta, somente leitura.
7. Validar na IDE: skill sob demanda, agent delegado, description curta, ausência de disparo em tarefa trivial.
8. Só então considerar `code-architect`, migrations avançadas, integrações e skills de stack, se um projeto real exigir.
9. Manter DDD, C4, microservices e commands Claude fora do núcleo.

A ordem pressupõe que as skills de planejamento e handoff da Fase 0.3.1 sejam aprovadas; arquitetura escreve no mesmo arquivo de tarefa, não num PRD paralelo.

---

## 13. Limitações da auditoria

1. A CLI `grok` continua ausente. `permissionMode: plan` e pré-carga de `skills` em agents não foram revalidados nesta IDE.
2. Context7 descreve principalmente a CLI. Rules `.mdc` e agents `.cursor/agents/` vêm da Fase 0.2.
3. Scripts externos foram lidos e não executados.
4. A busca foi seletiva. Componentes de arquitetura com nomes opacos podem ter ficado de fora.
5. Tamanhos em bytes não são tokens.
6. `c4-architecture` foi localizado; o inventário de bytes da árvore completa não foi repetido nesta passagem. A classificação ADIAR não depende desse total.
7. Não houve sessão empírica aplicando essas skills. Qualidade em uso real fica para depois da adaptação.
8. `qa-write-spec` não tem `SKILL.md` no source tree.
9. Aplicabilidade a FastAPI, Next.js, Alembic, Redis, LangGraph e MCP foi avaliada por existência e acoplamento, não por execução nesses stacks.

---

## Encerramento

A Fase 0.3.2 está concluída no nível de auditoria. Nenhum componente foi instalado. A Fase 0.3.3 não foi iniciada. Aguardo aprovação.
