# Auditoria de componentes de performance, escalabilidade e observabilidade

**Fase:** 0.3.7  
**Data:** 22 de dezembro de 2026  
**Repositório principal:** `/home/vipires/projetos/cursor_code`  
**Repositório de referência (somente consulta):** `/home/vipires/projetos/claude-code-templates`  
**Commit analisado:** `51690ba21b6836720b2943f916703c399cfc338e` (`51690ba2`)  
**Assunto do commit:** `release: 1.35.0 with --ade (Rex plugins) (#2255)`  
**Estado do repositório de referência:** `main` alinhado com `origin/main`; árvore limpa após a consulta.

Nenhum componente foi instalado, copiado ou executado. Nenhum script externo, instalador, benchmark, teste de carga, profiler, consulta a banco, Lighthouse ou Playwright foi executado. Nenhum serviço de observabilidade foi configurado. Nenhuma credencial foi lida. O repositório externo não foi modificado. A Fase 0.3.8 não foi iniciada.

Antecedentes lidos: `docs/AUDITORIA_GROK_BUILD.md`, `docs/VALIDACAO_GROK_BUILD.md`, `docs/AUDITORIA_CONTEXT_ENGINEERING.md`, `docs/AUDITORIA_PLANEJAMENTO_ARQUITETURA.md`, `docs/AUDITORIA_QUALIDADE_CODIGO.md`, `docs/AUDITORIA_TESTES_AUTOMATIZADOS.md`, `docs/AUDITORIA_SEGURANCA.md`, `docs/AUDITORIA_FRONTEND_DESIGN_UX.md`, `CHANGELOG.md`.

---

## 1. Resumo executivo

O catálogo de referência tem dezenas de skills, agents, commands, hooks e MCPs com “performance”, “observability”, “load”, “cache”, “SRE” ou “database optimizer” no nome. A maior parte é persona inflada, checklist com limites universais, command Claude com `` !`cmd` ``, agent que implementa com `Write`/`Edit`/`Bash`, ou material preso a uma stack ou a um vendor.

Nenhum artefato externo entra sem adaptação. Os textos úteis descrevem um processo, não um ganho medido: medir antes de otimizar; distinguir gargalo confirmado de risco estático; tratar índice, cache, fila e partição como decisão proporcional; registrar limitações.

Recomendação central:

1. **Duas skills sob demanda**, não um agent por técnica: `performance-engineering` (backend, banco, cache, filas, capacidade, frontend e carga) e `observability` (sinais, logs, métricas, traces, SLI/SLO proporcionais). Performance e custo de agentes de IA entram como referência da primeira skill, com recorte próprio de isolamento, qualidade e segurança.
2. **Não criar subagent de performance nesta primeira implementação.** Skill carregada pelo agente principal cobre a maioria das tarefas. Um revisor somente leitura só se justifica depois, em mudança de alto impacto, e só após validar isolamento de tools nesta IDE.
3. **Rules permanentes mínimas:** não apresentar estimativa como medição; não registrar segredo, dado pessoal ou contexto sensível de agente; não executar carga contra produção ou serviço externo sem autorização.
4. **Ferramentas determinísticas do projeto** (profiler, `EXPLAIN`, k6, Lighthouse, métricas já existentes) prevalecem sobre palpite do modelo. Esta fase não as executou.
5. **Não impor** Redis, RabbitMQ, Kafka, Celery, Kubernetes, microservices, sharding, LangSmith, Langfuse, OpenTelemetry, Prometheus ou Grafana como dependência do framework.
6. **Não impor** latência, throughput, bundle ou SLO universais. Os limites vêm dos requisitos do projeto.
7. Modelagem de dados permanece em `database-design`. Otimização de consulta, índice e pool entra depois, com evidência, sem duplicar a skill de desenho.
8. Frontend performance integra `frontend-design` e `interface-review`. Memoização indiscriminada fica recusada. Métrica de laboratório, métrica de usuário real e observação exploratória permanecem distintas.

| Classificação | Papel |
|---|---|
| ADOTAR | 0 |
| ADAPTAR | `performance-profiling` (processo); `performance-optimizer` (processo e padrões, sem limites universais); `k6-load-testing` (tipos de teste e critérios, sem instalar nem executar); `postgres-best-practices` (referência seletiva, só se o projeto usar Postgres); `core-web-vitals` (LCP/INP/CLS e distinção lab/campo); `observability-engineer` (sinais e segurança de log, sem stack enterprise); ideias de `monitoring-specialist` (quatro sinais dourados, RED, USE) |
| ADIAR | `development/performance` e `web-performance-optimization`; `react-component-performance` e `react-best-practices`; `web-quality-audit`; `postgresql-optimization` e skills Postgres/SQL de stack; `database-optimizer` (skill); `async-python-patterns`; Prometheus/Grafana; LangSmith/Phoenix/Langfuse; `prompt-caching`; RAG; filas de vendor (`inngest`, `trigger-dev`, `upstash-qstash`); `sre-engineer` e `chaos-engineer` como agents; `database-migration` |
| DESCARTAR | agents implementadores de performance, banco, GraphQL, React e SRE; commands Claude de `performance/`, `setup-load-testing` e `setup-monitoring-observability`; hooks e mods Claude; MCP Redis; duplicata `supabase-postgres-best-practices`; `postgresql-optimization` como orquestrador de skills inexistentes; stubs truncados; limites universais e métricas inventadas |

Otimização prematura é o risco dominante do catálogo: “quick wins” mandam criar índice, cache, CDN e memo sem baseline. Esta auditoria trata essas frases como risco, não como recomendação.

---

## 2. Commit analisado

| Campo | Valor |
|---|---|
| Caminho | `/home/vipires/projetos/claude-code-templates` |
| HEAD | `51690ba21b6836720b2943f916703c399cfc338e` |
| Abreviação | `51690ba2` |
| Branch | `main` (`main...origin/main`) |
| Mensagem | `release: 1.35.0 with --ade (Rex plugins) (#2255)` |
| Autor do commit | Daniel Avila |
| Data do commit | 22 de dezembro de 2026, 16:49:27 -0500 |
| Licença do repositório | MIT, Copyright (c) 2025 Daniel (San) Ávila |

O HEAD é o mesmo das Fases 0.3.1 a 0.3.6. Não houve `git pull`, checkout nem alteração de arquivos no repositório de referência. `git status` após a consulta: árvore limpa.

Licenças específicas observadas nesta fase:

| Componente | Licença | Atribuição |
|---|---|---|
| Maioria em `cli-tool/components/` | MIT do repositório | Manter aviso MIT se houver cópia substancial |
| `development/performance`, `core-web-vitals`, `web-quality-audit` | `license: MIT`; `metadata.author: web-quality-skills` | MIT |
| `postgres-best-practices` e `supabase-postgres-best-practices` | `license: MIT`; `metadata.author: supabase` | MIT; origem Supabase |
| `observability-langsmith`, `observability-phoenix` | `license: MIT`; autor Orchestra Research | MIT |
| `langfuse`, `prompt-caching`, `langgraph`, `rag-implementation` | metadata `vibeship-spawner-skills (Apache 2.0)` | Apache-2.0 se o texto for reutilizado |
| `react-best-practices` (web-development) | `license: MIT`; `author: Vercel Engineering` | MIT |
| `react-component-performance` | metadata `source: Dimillian/Skills (MIT)` | MIT |
| `k6-load-testing` | `author: Kairo Official`; sem `license` no frontmatter | Confirmar licença efetiva antes de reutilizar texto |

---

## 3. Metodologia

1. Leitura dos relatórios das fases 0.1, 0.2, 0.3.1 a 0.3.6 e do `CHANGELOG.md`.
2. Confirmação do HEAD do repositório de referência.
3. Consulta ao Context7: bibliotecas `/xai-org/grok-build` e `/llmstxt/cursor_llms-full_txt`, sobre `SKILL.md` (`name`, `description`, `when-to-use`, `allowed-tools`, `disable-model-invocation`, `license`), frontmatter de agents (`tools`, `disallowedTools`, `permissionMode`, `skills`, `mcpInheritance`) e rules / `AGENTS.md`. Rules `.mdc` com `alwaysApply` e `globs` foram confirmadas na documentação Cursor e na validação empírica da Fase 0.2.
4. Busca seletiva em `cli-tool/components/` por nomes e categorias: performance, profiling, observability, k6, load, cache, monitor, tracing, postgres, database optimizer, Core Web Vitals, LangSmith, Phoenix, Langfuse, prompt caching, RAG, async, filas, SRE, chaos.
5. Leitura direcionada de `SKILL.md`, agents, commands, rules Postgres, hooks e scripts. Scripts foram lidos; nenhum foi executado. O dashboard foi usado só para localizar réplicas.
6. Classificação contra o layout aprovado, a validação empírica da IDE e as auditorias anteriores, sem duplicar planejamento, arquitetura, revisão de código, testes, segurança ou frontend.

Classificações: **ADOTAR**, **ADAPTAR**, **ADIAR**, **DESCARTAR**. Impacto de contexto é qualitativo (tamanho em disco, gatilho, sobreposição). Não é medição de tokens. Números de latência, throughput ou “100–1000x” citados pelos componentes externos **não** são medições desta auditoria.

Compatibilidade com a IDE (Fase 0.2):

- Skills em `.agents/skills/`; corpo lido quando a skill se aplica.
- Agents em `.cursor/agents/`; delegação observada.
- Rules em `.cursor/rules/*.mdc` com `alwaysApply` e `globs`.
- `AGENTS.md` da raiz carregado; aninhado não carregou.
- Subagents nativos observados: `generalPurpose`, `explore`, `cursor-guide`, `ci-investigator`, `bugbot`, `security-review`, `best-of-n-runner`.
- A CLI documenta `tools`, `disallowedTools`, `permissionMode` e `mcpInheritance`. A Fase 0.2 **não** comprovou que esta IDE aplica allowlist de tools nem herança seletiva de MCP.

A documentação Context7 de Grok Build descreve sobretudo a CLI. Rules `.mdc` e o layout da IDE vêm da Fase 0.2 e da documentação Cursor. Onde CLI e IDE divergem, prevalece a Fase 0.2.

Esta fase **não** instalou nem executou k6, Locust, Lighthouse, pytest-benchmark, profilers, `EXPLAIN ANALYZE` ou qualquer consulta a banco.

---

## 4. Inventário dos componentes

Caminhos relativos a `cli-tool/components/`, salvo indicação. Tamanhos em bytes.

### 4.1 Skills de performance, profiling e carga

| Nome | Caminho | SKILL.md / árvore | Classe |
|---|---|---|---|
| performance-profiling | `skills/development/performance-profiling/` | SKILL.md 3 101; script 2 657; árvore 5 758 | ADAPTAR |
| performance-optimizer | `skills/productivity/performance-optimizer/` | SKILL.md 8 540; README 465 | ADAPTAR |
| k6-load-testing | `skills/development/k6-load-testing/SKILL.md` | 14 425 | ADAPTAR |
| performance | `skills/development/performance/SKILL.md` | 9 229 | ADIAR |
| core-web-vitals | `skills/development/core-web-vitals/` | SKILL.md 11 669; árvore 16 100 | ADAPTAR |
| web-performance-optimization | `skills/web-development/web-performance-optimization/SKILL.md` | 16 073 | ADIAR |
| react-component-performance | `skills/web-development/react-component-performance/SKILL.md` | 4 779 | ADIAR |
| react-best-practices | `skills/web-development/react-best-practices/` | SKILL.md 7 375; árvore 111 227 | ADIAR |
| web-quality-audit | `skills/development/web-quality-audit/` | SKILL.md 6 628; árvore 8 641 | ADIAR |

A Fase 0.3.4 já havia adiado `k6-load-testing` para esta fase. A Fase 0.3.6 já havia adiado `web-performance-optimization`, `react-component-performance` e `web-quality-audit`.

### 4.2 Skills de banco, concorrência e filas

| Nome | Caminho | Tamanho | Classe |
|---|---|---|---|
| postgres-best-practices | `skills/development/postgres-best-practices/` | SKILL.md 1 878; AGENTS.md 44 927; árvore 101 296 | ADAPTAR (referência seletiva) |
| supabase-postgres-best-practices | `skills/database/supabase-postgres-best-practices/` | SKILL.md 1 887; árvore 101 254 | DESCARTAR (duplicata; só `SKILL.md` e `README.md` diferem) |
| postgresql-optimization | `skills/database/postgresql-optimization/SKILL.md` | 3 821 | DESCARTAR |
| postgresql | `skills/database/postgresql/SKILL.md` | 16 989 | ADIAR |
| postgres-schema-design | `skills/database/postgres-schema-design/SKILL.md` | 16 083 | ADIAR |
| database-optimizer (skill) | `skills/database/database-optimizer/SKILL.md` | lido; persona e sharding | ADIAR |
| sql-pro | `skills/database/sql-pro/SKILL.md` | 7 780 | ADIAR |
| database-migration | `skills/database/database-migration/SKILL.md` | 11 085 | ADIAR (já na 0.3.2) |
| readonly-sql-guard | `skills/database/readonly-sql-guard/SKILL.md` | 4 743 | fora do recorte de adoção; segurança de SQL de agente |
| async-python-patterns | `skills/development/async-python-patterns/` | SKILL.md 1 735; playbook 17 935 | ADIAR |
| inngest | `skills/workflow-automation/inngest/SKILL.md` | 1 539 | ADIAR |
| trigger-dev | `skills/workflow-automation/trigger-dev/SKILL.md` | 2 358 | ADIAR |
| upstash-qstash | `skills/web-development/upstash-qstash/SKILL.md` | 2 409 | ADIAR |
| database-design | `skills/development/database-design/` | SKILL.md 1 527 | já ADAPTAR na 0.3.2; não reclassificar |
| api-patterns | `skills/development/api-patterns/` | SKILL.md 2 435 | já ADAPTAR na 0.3.2; paginação já coberta |

`postgresql-optimization` manda invocar `sql-optimization-patterns`, `database-admin`, `grafana-dashboards` e `prometheus-configuration`. `sql-optimization-patterns` **não existe** neste commit.

### 4.3 Skills de observabilidade e agentes de IA

| Nome | Caminho | Tamanho | Classe |
|---|---|---|---|
| observability-engineer | `skills/development/observability-engineer/SKILL.md` | 12 998 | ADAPTAR (princípios; não o texto) |
| prometheus-configuration | `skills/development/prometheus-configuration/SKILL.md` | 10 644 | ADIAR |
| grafana-dashboards | `skills/development/grafana-dashboards/SKILL.md` | 8 673 | ADIAR |
| observability-langsmith | `skills/ai-research/observability-langsmith/` | SKILL.md 9 711; árvore 32 700 | ADIAR |
| observability-phoenix | `skills/ai-research/observability-phoenix/` | SKILL.md 11 466; árvore 37 687 | ADIAR |
| langfuse | `skills/ai-research/langfuse/SKILL.md` | 5 814 | ADIAR |
| prompt-caching | `skills/ai-research/prompt-caching/SKILL.md` | 1 832; stub truncado | DESCARTAR |
| langgraph | `skills/ai-research/langgraph/SKILL.md` | 7 419 | ADIAR (já na 0.3.2) |
| rag-implementation | `skills/ai-research/rag-implementation/SKILL.md` | 1 893; stub truncado | DESCARTAR |
| rag-engineer e demais `rag-*` | `skills/ai-research/rag-*/` | vários | ADIAR / DESCARTAR stubs |

Não foi encontrada skill madura e agnóstica para Locust, OpenTelemetry genérico, circuit breaker, capacity planning ou custo de agente. A lacuna fica para componente próprio.

### 4.4 Agents

| Nome | Caminho | Bytes | Classe |
|---|---|---|---|
| performance-engineer | `agents/development-tools/performance-engineer.md` | 9 111 | DESCARTAR |
| performance-engineer | `agents/performance-testing/performance-engineer.md` | 1 106 | DESCARTAR (mesmo `name`) |
| performance-profiler | `agents/development-tools/performance-profiler.md` | 24 009 | DESCARTAR |
| load-testing-specialist | `agents/performance-testing/load-testing-specialist.md` | 1 448 | DESCARTAR |
| react-performance-optimization | `agents/performance-testing/react-performance-optimization.md` | 2 182 | DESCARTAR |
| web-vitals-optimizer | `agents/performance-testing/web-vitals-optimizer.md` | 1 442 | DESCARTAR |
| react-performance-optimizer | `agents/web-tools/react-performance-optimizer.md` | 11 502 | DESCARTAR |
| database-optimizer | `agents/database/database-optimizer.md` | 9 218 | DESCARTAR |
| database-optimization | `agents/database/database-optimization.md` | 1 433 | DESCARTAR |
| database-administrator | `agents/database/database-administrator.md` | 10 251 | DESCARTAR |
| database-admin | `agents/database/database-admin.md` | 1 860 | DESCARTAR |
| graphql-performance-optimizer | `agents/api-graphql/graphql-performance-optimizer.md` | 28 230 | DESCARTAR |
| mongodb-performance-advisor | `agents/programming-languages/mongodb-performance-advisor.md` | 4 544 | DESCARTAR |
| sre-engineer | `agents/devops-infrastructure/sre-engineer.md` | 10 606 | ADIAR (ideias; o agent atual não entra) |
| monitoring-specialist | `agents/devops-infrastructure/monitoring-specialist.md` | 1 250 | ADAPTAR (ideias; não copiar o agent) |
| performance-monitor | `agents/expert-advisors/performance-monitor.md` | 12 098 | DESCARTAR |
| chaos-engineer | `agents/development-tools/chaos-engineer.md` | 9 458 | ADIAR |
| dynatrace-expert | `agents/security/dynatrace-expert.md` | 25 693 | DESCARTAR |
| elasticsearch-observability | `agents/security/elasticsearch-observability.md` | 3 188 | DESCARTAR |
| power-bi-performance-expert | `agents/expert-advisors/power-bi-performance-expert.md` | 15 843 | DESCARTAR |

Há colisão de `name: performance-engineer` entre `development-tools` e `performance-testing`.

### 4.5 Commands, hooks, mods, settings e MCP

| Nome | Caminho | Bytes | Classe |
|---|---|---|---|
| performance-audit | `commands/performance/performance-audit.md` | 3 541 | DESCARTAR |
| optimize-api-performance | `commands/performance/optimize-api-performance.md` | 5 470 | DESCARTAR |
| optimize-database-performance | `commands/performance/optimize-database-performance.md` | 3 631 | DESCARTAR |
| implement-caching-strategy | `commands/performance/implement-caching-strategy.md` | 4 035 | DESCARTAR |
| add-performance-monitoring | `commands/performance/add-performance-monitoring.md` | 3 900 | DESCARTAR |
| optimize-bundle-size | `commands/performance/optimize-bundle-size.md` | 3 660 | DESCARTAR |
| optimize-memory-usage | `commands/performance/optimize-memory-usage.md` | 4 099 | DESCARTAR (já na 0.3.1) |
| optimize-build | `commands/performance/optimize-build.md` | 5 100 | DESCARTAR |
| setup-cdn-optimization | `commands/performance/setup-cdn-optimization.md` | 3 719 | DESCARTAR |
| system-behavior-simulator | `commands/performance/system-behavior-simulator.md` | 17 622 | DESCARTAR |
| setup-load-testing | `commands/testing/setup-load-testing.md` | 2 437 | DESCARTAR (já na 0.3.4) |
| setup-monitoring-observability | `commands/setup/setup-monitoring-observability.md` | 1 982 | DESCARTAR |
| nextjs-performance-audit | `commands/nextjs-vercel/nextjs-performance-audit.md` | 16 656 | DESCARTAR |
| supabase-performance-optimizer | `commands/database/supabase-performance-optimizer.md` | 2 353 | DESCARTAR |
| performance-monitor hook | `hooks/performance/performance-monitor.json` | 957 | DESCARTAR |
| performance-budget-guard | `hooks/performance/performance-budget-guard.json` | 4 551 | DESCARTAR |
| langsmith-tracing hook | `hooks/monitoring/langsmith-tracing.json` | 1 142 | DESCARTAR |
| langsmith-tracing setting | `settings/telemetry/langsmith-tracing.json` | 594 | DESCARTAR |
| prompt-cache-control | `mods/observability/prompt-cache-control/` | mod Claude | DESCARTAR |
| redis MCP | `mcps/database/redis.json` | pede `REDIS_URL` | DESCARTAR |
| api_load_tester.py | `skills/development/senior-backend/scripts/` | 3 122 | DESCARTAR (já na 0.3.2) |
| lighthouse_audit.py | `skills/development/performance-profiling/scripts/` | 2 657 | DESCARTAR o script; skill ADAPTAR |

Duplicatas confirmadas: dois `performance-engineer`; `postgres-best-practices` e `supabase-postgres-best-practices`; `database-optimizer` skill e agent; `database-admin` e `database-administrator`; performance web em `performance`, `core-web-vitals`, `web-performance-optimization` e `web-quality-audit`; observabilidade LLM em LangSmith, Phoenix e Langfuse.

---

## 5. Análise individual

Impacto de contexto: B baixo, M médio, A alto. Qualitativo. Tamanhos em bytes.

### 5.1 performance-profiling — ADAPTAR

- **Caminho:** `skills/development/performance-profiling/SKILL.md`
- **Tipo:** skill + script
- **Finalidade:** perfilar antes de otimizar; Core Web Vitals; escolha de ferramenta.
- **Estrutura:** SKILL.md 3 101; `scripts/lighthouse_audit.py` 2 657. Frontmatter: `name`, `description`, `allowed-tools: Read, Glob, Grep, Bash`. Sem `license`.
- **Dependências:** Lighthouse CLI no script. Esta fase não o executou.
- **Compatibilidade:** skill portável após remover o script e o `Bash` implícito. Description genérica demais.
- **Qualidade:** o processo de quatro passos (baseline → identificar → corrigir → validar) e a distinção Lighthouse / CI / RUM são o melhor núcleo encontrado. Tabela de CWV já usa INP. Anti-padrões recusam palpite e micro-otimização.
- **Riscos:** o corpo manda executar o script; “quick wins” listam compressão, lazy load e code split sem evidência local; foco quase só em página web.
- **Sobreposição:** `performance`, `core-web-vitals`, `web-performance-optimization`.
- **Alterações:** generalizar para backend, banco e agente; proibir apresentar Lighthouse como medição de usuário real; não instalar Lighthouse; description com gatilhos específicos.
- **Benefício:** processo curto de evidência.
- **Classe:** ADAPTAR.

### 5.2 performance-optimizer — ADAPTAR

- **Caminho:** `skills/productivity/performance-optimizer/SKILL.md`
- **Tipo:** skill
- **Finalidade:** achar e corrigir gargalo em código, banco e API; medir antes e depois.
- **Frontmatter:** `name`, `description`, metadata community. Sem `license`.
- **Qualidade:** cobre N+1, índice, paginação, payload, paralelismo, vazamento de listener, stream, e a seção “quando não otimizar”. Pede verificação funcional depois da mudança.
- **Problemas:** limites universais (`API < 200ms`, `query < 50ms`, `bundle < 200KB`); “quick wins” mandam criar índice e cache sem baseline; exemplo de cache em `Map` de processo sem isolamento, TTL seguro ou invalidação; memoização React como padrão; `EXPLAIN ANALYZE` no texto (esta fase não executa); números “100x” são ilustração, não medição.
- **Impacto:** M se carregada inteira; o risco maior é comportamental.
- **Alterações:** reescrever como skill própria; limites só do projeto; cache só com chave, TTL, invalidação, autorização e consistência; índice só com consulta e evidência.
- **Classe:** ADAPTAR.

### 5.3 k6-load-testing — ADAPTAR

- **Caminho:** `skills/development/k6-load-testing/SKILL.md`
- **Tipo:** skill
- **Finalidade:** cenários k6, tipos de teste, thresholds, CI.
- **Frontmatter:** `name`, `description`, `category`, `risk: safe`, `author: Kairo Official`, `tools: [claude, cursor, gemini]`. Sem `license`.
- **Dependências:** k6; exemplos apontam Grafana Cloud, InfluxDB, Prometheus.
- **Qualidade:** distingue smoke, load, stress, spike e soak; pede smoke antes de escalar; thresholds devem seguir SLA; resultados inconsistentes pedem controle de ambiente.
- **Problemas:** instalação (`brew`, `choco`, apt); exemplos contra `httpbin.test.k6.io` e `api.example.com`; tabela “Good/Warning/Bad” com p95 &lt; 300 ms e erro &lt; 0,1% como se fossem universais; `users.json` com senha; CI diário contra `main` sem ambiente autorizado; `risk: safe` apesar de carga; não proíbe produção nem serviço externo.
- **Scripts:** nenhum no diretório; o texto contém comandos de instalação e execução. Não executados.
- **Alterações:** não instalar; não executar nesta fase de implementação do framework sem pedido; ambiente local ou de teste autorizado; limites do projeto; credencial só por variável já existente, nunca no repositório; k6 é exemplo, Locust e outros valem se o projeto já os tiver.
- **Classe:** ADAPTAR. A Fase 0.3.4 estava certa em adiar a execução; o texto de método entra agora, reescrito.

### 5.4 core-web-vitals — ADAPTAR

- **Caminho:** `skills/development/core-web-vitals/SKILL.md`
- **Tipo:** skill + `references/LCP.md`
- **Finalidade:** LCP, INP e CLS.
- **Frontmatter:** `license: MIT`; `author: web-quality-skills`.
- **Qualidade:** métricas atuais (INP, não FID); percentil 75 de visitas; causas comuns; RUM via `web-vitals`.
- **Problemas:** trata ranking de busca como objetivo padrão; snippets Next/React/Vue; envio a `gtag`; thresholds “Good” do Google não são SLO do produto.
- **Integração:** `frontend-design` e `interface-review` observam latência percebida; esta skill não substitui essas duas.
- **Alterações:** laboratório ≠ campo ≠ observação exploratória; não executar Lighthouse nesta fase nem por padrão; não impor 2,5 s / 200 ms / 0,1 como aceite universal.
- **Classe:** ADAPTAR como referência de frontend da skill própria.

### 5.5 development/performance — ADIAR

- **Caminho:** `skills/development/performance/SKILL.md` (9 229)
- **Finalidade:** otimização web profunda, budgets, caminho crítico, imagens, fontes, cache HTTP, service worker.
- **Frontmatter:** MIT; web-quality-skills.
- **Problemas:** budgets universais (JS &lt; 300 KB, página &lt; 1,5 MB); TTFB &lt; 800 ms; tabela de medição ainda lista TBT/TTI e **omite INP e CLS**; aponta `../core-web-vitals/SKILL.md`; service worker e CDN como passo natural; manda `npx lighthouse`.
- **Sobreposição:** `core-web-vitals` é mais atual nas métricas.
- **Classe:** ADIAR. Ideias de recurso e cache HTTP só entram na referência frontend, depois de cortar budgets universais.

### 5.6 web-performance-optimization — ADIAR

- **Caminho:** `skills/web-development/web-performance-optimization/SKILL.md` (16 073)
- **Problemas:** ainda usa FID (substituído por INP); exemplos com “melhoria de 75%” fictícia; processo de cinco passos razoável, porém inchado.
- **Classe:** ADIAR, como a Fase 0.3.6 já registrou. Não copiar FID.

### 5.7 react-component-performance — ADIAR

- **Caminho:** `skills/web-development/react-component-performance/SKILL.md` (4 779)
- **Qualidade:** pede profiler, baseline, isolar estado que dispara render, memo só com props estáveis, virtualizar lista. Recusa memo cego no fluxo, embora o checklist ainda empurre `useCallback`/`useMemo`.
- **Limite:** só React. Independência de stack impede adoção agora.
- **Classe:** ADIAR até um projeto React real pedir.

### 5.8 postgres-best-practices — ADAPTAR como referência seletiva

- **Caminho:** `skills/development/postgres-best-practices/`
- **Tipo:** skill + 30+ rules + `AGENTS.md` compilado de 44 927 bytes
- **Frontmatter:** MIT; author supabase.
- **Qualidade:** regras curtas de índice, N+1, paginação, pool, limites de conexão, locks, transações curtas, `EXPLAIN`, `pg_stat_statements`. Distingue categorias. Útil quando o banco **é** Postgres.
- **Problemas:** `impactDescription` promete “100–1000x” e “10–100x” sem medição local; `schema-partitioning` trata partição como correção de tabela grande; `conn-pooling` sugere fórmula de pool e PgBouncer como padrão; `AGENTS.md` de 45 KB não pode entrar no contexto; notas específicas de Supabase/RLS.
- **Integração com `database-design`:** modelagem (normalização, chaves, tipos) fica na skill da Fase 0.3.2. Esta referência só entra em otimização, e só depois de padrão de consulta conhecido. Índice, partição, réplica e shard **não** são default.
- **Esta fase não executou SQL nem EXPLAIN.**
- **Alterações:** leitura seletiva de uma rule; nunca o `AGENTS.md` compilado; nunca aplicar a MySQL/SQLite sem dizer a diferença; números de impacto viram hipótese.
- **Classe:** ADAPTAR como referência, não como skill always-on.

### 5.9 supabase-postgres-best-practices — DESCARTAR

Mesma árvore de rules. Diferem só `SKILL.md` (`name`) e `README.md`. Manter as duas duplicaria gatilho. Preferir a cópia `development/postgres-best-practices` se houver adaptação.

### 5.10 postgresql-optimization — DESCARTAR

Workflow que orquestra skills, várias inexistentes (`sql-optimization-patterns`, `database-admin`). Quality gates pedem “performance improved” e “monitoring in place” sem evidência. Não é skill de conteúdo.

### 5.11 database-optimizer (skill) — ADIAR

Persona de especialista; lista sharding, Redis em três camadas, NewSQL e cloud. Há frases boas (“índice pelo padrão de consulta”, “medir primeiro”). O corpo empurra cache distribuído, APM e particionamento cedo demais. `database-design` já cobre N+1 e índice em nível de desenho. Reavaliar se um projeto multi-banco pedir.

### 5.12 observability-engineer — ADAPTAR princípios

- **Caminho:** `skills/development/observability-engineer/SKILL.md` (12 998)
- **Frontmatter:** sem `license`; metadata community; `risk: unknown`.
- **Qualidade útil:** quando usar / quando não usar; não logar segredo; alerta com pouco ruído; SLI/SLO; correlação.
- **Problemas:** persona enterprise; Prometheus, Grafana, Datadog, ELK, Kubernetes, chaos, SOC2, ML de anomalia; “implementar monitoramento abrangente antes dos problemas”; exemplos de 50+ serviços e 10 TB/dia. Isso é inventário de vendor, não critério.
- **Alterações:** skill própria curta; maturidade do projeto define o sinal; OpenTelemetry, Prometheus e Grafana são exemplos; logs estruturados sem dado pessoal; health/readiness só quando houver orquestrador ou balanceador que os consuma.
- **Classe:** ADAPTAR os princípios. O texto atual não entra.

### 5.13 monitoring-specialist — ADAPTAR ideias; DESCARTAR o agent

1 250 bytes. `Use PROACTIVELY`. `tools: Read, Write, Edit, Bash`. O miolo (latência, tráfego, erros, saturação; RED; USE; alertar sintoma) cabe na skill de observabilidade. O agent implementa stack e não entra.

### 5.14 LangSmith, Phoenix, Langfuse — ADIAR

Úteis só se o projeto **já** instrumenta LLM. Pedem pacote, conta e chave. Phoenix cita OpenTelemetry. Langfuse pede `pk-`/`sk-` no exemplo. Nenhum vira dependência do Cursor Code. A skill própria deve listar o que medir (latência total e por etapa, tokens, chamadas, falhas, retries, custo por tarefa, sucesso funcional) sem escolher vendor.

### 5.15 prompt-caching — DESCARTAR

Stub truncado (“K” no meio da frase), já visto na Fase 0.3.1. Promete “reduziu custos em 90%”. Cache de resposta sem isolamento por usuário é risco de segurança, já alinhado à Fase 0.3.5.

### 5.16 Agents de performance — DESCARTAR

Padrão comum:

- `Write`, `Edit`, `Bash`; vários `Use PROACTIVELY`.
- Description com `<example>` enorme (`performance-engineer` de development-tools, `sre-engineer`, `graphql-performance-optimizer`, `performance-monitor`).
- Protocolo fictício de `context-manager`.
- Entrega com números inventados (“melhorou 68%”, “245% throughput”).
- `database-optimizer` impõe query &lt; 100 ms, índice &gt; 95%, cache hit &gt; 90%.
- `performance-profiler` (24 KB) injeta profiler Node com dependências `v8-profiler-next` e `memwatch`.
- `web-vitals-optimizer` ainda fala FID.
- `graphql-performance-optimizer` tem `permissionMode: acceptEdits` e 28 KB.
- `sre-engineer` recomenda SLO 99,95% e error budget no próprio exemplo de description.

Nenhum é somente leitura. Isolamento por frontmatter continua não verificado nesta IDE.

### 5.17 Commands, hooks e MCP — DESCARTAR

Commands usam `$ARGUMENTS`, `@arquivo` e `` !`cmd` ``, formato Claude. `performance-audit` dispara `npm run build` e `npm list`. `setup-load-testing` manda instalar framework e “complete load testing setup”. `setup-monitoring-observability` pede plataforma completa. `implement-caching-strategy` empurra Redis/Memcached e service worker.

Hooks: `performance-monitor` grava CSV em `~/.claude/`; `performance-budget-guard` impõe 350 KB e 100 KB por arquivo, específico de Next.js; `langsmith-tracing` envia transcript a serviço externo e pede API key.

MCP Redis pede `REDIS_URL` e `uvx`. Fora do layout. Não configurar.

### 5.18 k6 versus setup-load-testing

A skill descreve método. O command instala e configura. A Fase 0.3.4 descartou o command; esta fase mantém o descarte e adapta só o método da skill.

---

## 6. Matriz comparativa

Legenda de impacto: B baixo, M médio, A alto. Qualitativo.

| Componente | Tipo | Stack | Escreve / executa | Carga | Impacto | Classe |
|---|---|---|---|---|---|---|
| performance-profiling | skill | web no texto | script Lighthouse | sob demanda | B | ADAPTAR |
| performance-optimizer | skill | JS/React/SQL | sugere EXPLAIN e cache | sob demanda | M | ADAPTAR |
| k6-load-testing | skill | HTTP/k6 | instala e executa k6 | sob demanda | M | ADAPTAR |
| core-web-vitals | skill | web | sugere Lighthouse/RUM | sob demanda | M | ADAPTAR |
| postgres-best-practices | skill + rules | Postgres | SQL de exemplo | seletiva | A se AGENTS.md | ADAPTAR |
| observability-engineer | skill | enterprise | desenha stack | sob demanda | A | ADAPTAR princípios |
| monitoring-specialist | agent | Prometheus/Grafana | sim | lista de agents | B no corpo; A na ação | ADAPTAR ideias |
| development/performance | skill | web | npx lighthouse | sob demanda | M | ADIAR |
| web-performance-optimization | skill | web | Lighthouse | sob demanda | A | ADIAR |
| react-component-performance | skill | React | profiler | sob demanda | B | ADIAR |
| k6 / Locust / Lighthouse | ferramenta | projeto | execução | n/a | n/a | usar só se já existir e houver autorização |
| performance-engineer (agents) | agent | agnóstica no discurso | sim | description enorme | A | DESCARTAR |
| performance-profiler | agent | Node no código | sim | 24 KB | A | DESCARTAR |
| database-optimizer agent | agent | multi-DB | sim | description enorme | A | DESCARTAR |
| commands performance/* | command | Claude | `!cmd` | n/a | M | DESCARTAR |
| hooks/mods/MCP Redis | Claude / MCP | Claude / Redis | sim | n/a | M | DESCARTAR |
| LangSmith/Phoenix/Langfuse | skill | vendor LLM | instala SDK | sob demanda | M | ADIAR |
| prompt-caching / rag-implementation | skill stub | — | — | B | B | DESCARTAR |

---

## 7. Mapa de sobreposição

| Tema | Componentes | Dono proposto no Cursor Code |
|---|---|---|
| Processo medir → corrigir → validar | `performance-profiling`, `performance-optimizer`, agents `performance-*` | skill `performance-engineering` |
| Carga e regressão de performance | `k6-load-testing`, `setup-load-testing`, `load-testing-specialist` | mesma skill; execução só com autorização |
| SQL, índice, N+1, pool | `postgres-best-practices`, `database-design/optimization.md`, `database-optimizer`, commands de DB | modelagem: `database-design`; otimização: referência da skill de performance |
| Paginação e payload | `api-patterns/response.md`, `performance-optimizer` | `api-design` no contrato; performance só quando houver risco de volume |
| Cache HTTP / CDN / SW | `development/performance`, `implement-caching-strategy` | referência frontend; cache de aplicação na skill de performance |
| CWV e render | `core-web-vitals`, `web-performance-optimization`, `react-component-performance`, `frontend-design` | `frontend-design` / `interface-review` + referência CWV |
| Logs, métricas, traces, SLO | `observability-engineer`, `monitoring-specialist`, Prometheus, Grafana, commands de setup | skill `observability` |
| Traces de LLM | LangSmith, Phoenix, Langfuse, hook LangSmith | referência de agentes; vendor só se o projeto já usar |
| Custo e contexto de agente | `prompt-caching`, skills da Fase 0.3.1 | Fase 0.3.1 (contexto) + referência de performance de agente |
| Filas e workers | `inngest`, `trigger-dev`, QStash, async Python | skill de performance avalia necessidade; stack fica adiada |
| Revisão de diff | `code-reviewer` (0.3.3) | review aponta risco estático; não declara gargalo medido |
| Segurança de cache, log e tenant | Fase 0.3.5 | `agent-security` e secure coding; performance não relaxa isolamento |

Não criar skill por tecnologia (k6, Redis, Postgres, React, LangSmith). Referências internas bastam.

---

## 8. Riscos e incompatibilidades

1. **Otimização prematura.** Quick wins de índice, cache, CDN, memo e pool aparecem como lista padrão.
2. **Limites universais.** p95 200/300/500 ms, query 50/100 ms, bundle 200/350 KB, SLO 99,9/99,95%. Sem requisito, isso é ficção.
3. **Métrica inventada.** Agents prometem percentual de ganho no texto de entrega.
4. **Análise estática tratada como gargalo.** N+1 no código é risco; só medição ou plano de execução confirma impacto.
5. **Carga contra alvo errado.** Skills e commands não proíbem produção nem SaaS de terceiro. Exemplos usam hosts externos.
6. **Segredo em teste.** k6 exemplifica senha em JSON e header Authorization.
7. **Cache sem isolamento.** `Map` global e cache de resposta LLM podem vazar dado entre usuários.
8. **Observabilidade com dado sensível.** Hook LangSmith envia transcript. Logs de prompt podem carregar PII e segredo.
9. **`AGENTS.md` de 45 KB** na skill Postgres estoura contexto se alguém o tratar como instrução de projeto. Nesta IDE, `AGENTS.md` aninhado nem carregou na Fase 0.2; o risco volta se o arquivo for lido por engano.
10. **Commands e hooks Claude** incompatíveis com o layout aprovado.
11. **Agents com escrita** contradizem o modelo B das fases 0.3.3, 0.3.5 e 0.3.6.
12. **FID obsoleto** em `web-performance-optimization` e `web-vitals-optimizer`.
13. **Partição, réplica e shard** aparecem como capacidade avançada sem critério de volume.
14. **Retry agressivo** e cache podem mascarar falha e furar autorização.
15. **A IDE não comprovou** allowlist de tools. Instrução “somente leitura” não isola o agent.

---

## 9. Componentes recomendados

Nada se instala nesta fase. Após aprovação, a implementação futura deve **reescrever**, não copiar.

| Peça futura | Origem de ideias | Destino |
|---|---|---|
| Skill `performance-engineering` | `performance-profiling`, `performance-optimizer`, `k6-load-testing`, `core-web-vitals` | `.agents/skills/performance-engineering/` |
| Referência `database-optimization.md` | rules Postgres + `database-design/optimization.md` | dentro da skill, leitura seletiva |
| Referência `frontend-performance.md` | `core-web-vitals`; trechos de `development/performance` | dentro da skill; `frontend-design` aponta para ela |
| Referência `agent-performance.md` | lacuna do catálogo; métricas da seção 14 | dentro da skill |
| Referência `load-testing.md` | `k6-load-testing` reescrito | dentro da skill |
| Skill `observability` | `observability-engineer` + `monitoring-specialist` | `.agents/skills/observability/` |
| Rules mínimas | restrições desta fase | `.cursor/rules/*.mdc` |
| Docs de projeto | riscos futuros e baseline | `docs/` do projeto consumidor, não do framework vazio |

Não recomendados agora: subagent `performance-reviewer`; skills Prometheus, Grafana, k6, Postgres, React, LangSmith; MCP Redis; qualquer command ou hook do catálogo.

`database-design` e `api-patterns` permanecem como a Fase 0.3.2 classificou. Esta auditoria só define a fronteira: desenho versus otimização.

---

## 10. Estratégia de performance backend

Objetivo: achar trabalho desnecessário e contenção **com evidência**, e só então mudar código.

Investigar, nesta ordem:

1. Requisitos e baseline existentes (logs, métricas, relato reproduzível). Sem isso, o achado é hipótese.
2. Consultas redundantes e N+1 no caminho quente.
3. I/O bloqueante em request síncrono; trabalho que cabe em fila **depois** de justificar a fila.
4. Serialização e payload acima do contrato.
5. Lista sem paginação.
6. Conexão por request, pool mal dimensionado, timeout ausente ou retry sem teto.
7. Memória que cresce, handle não fechado, lock longo, transação com I/O externo.

Distinção obrigatória no relatório:

| Tipo | Exemplo | O que o agente pode dizer |
|---|---|---|
| Risco estático | loop com query por item | “padrão N+1 possível em `arquivo:linha`” |
| Gargalo confirmado | métrica, profile ou plano já existente no projeto | “neste ambiente, esta etapa domina o tempo” |
| Sem evidência | “deve estar lento” | não afirmar; pedir medição ou marcar limitação |

Não apresentar estimativa como medição. Não otimizar caminho frio. Não introduzir cache para esconder consulta ruim. Timeout, retry e backpressure seguem o contrato e a capacidade do dependente. Retry sem jitter e sem teto é risco de amplificação.

`code-reviewer` pode apontar o risco estático. Confirmação fica para medição autorizada, fora desta fase de auditoria.

---

## 11. Estratégia de otimização de banco de dados

Fronteira com `database-design`:

| Modelagem | Otimização |
|---|---|
| Entidades, chaves, tipos, nulidade, invariantes | Índice para predicado e join reais |
| Relacionamentos e normalização | Reescrita de consulta e lote |
| Contrato de migration | Expand/contract, lock, tabela grande |
| Escolha do banco | Pool, timeout, isolamento |

Regras:

- Não recomendar índice, partição, réplica ou shard por padrão.
- Índice pede predicado frequente, seletividade e custo de escrita. “Skip indexing” da skill `database-design` original é tão inadequado quanto indexar tudo.
- N+1 se corrige com lote, join ou dataloader, conforme a stack já usada.
- Paginação: offset só em conjunto pequeno e estável; keyset/cursor quando o volume crescer. `api-patterns` já descreve o trade-off.
- Pool: usar o mecanismo da stack; tamanho vem de conexões máximas do banco e concorrência real, não de fórmula copiada.
- Transação curta; sem chamada HTTP dentro da transação.
- Migration em volume alto: lock, rewrite de tabela, backfill em lote, rollback. Detalhe continua adiado na skill `database-migration`.
- `EXPLAIN` / `EXPLAIN ANALYZE` só com autorização, em ambiente adequado, em fase posterior. Esta auditoria não consulta banco.
- Postgres rules só quando o projeto for Postgres. SQLite, MySQL e outros pedem diferença explícita.

---

## 12. Estratégia de escalabilidade progressiva

Começar pelo desenho mais simples que atende o volume **declarado**. Monólito modular é opção válida.

Registrar no plano, quando a tarefa tiver risco de capacidade:

- usuários e concorrência esperados, se conhecidos;
- ordem de grandeza de dados;
- dependências externas e seus limites;
- o que ainda é desconhecido.

Escada proporcional:

1. Corrigir consulta, payload, paginação e trabalho síncrono.
2. Ajuste vertical e limites de processo, se a medição apontar saturação.
3. Cache local ou HTTP, com invalidação.
4. Fila e worker, com idempotência, retry com backoff, DLQ e limite de concorrência.
5. Réplica de leitura, se leitura e atraso forem aceitáveis.
6. Separação de serviço, Kubernetes ou shard **somente** se o monólito medido não atender e o custo operacional for aceito.

Critério para mudança arquitetural: gargalo confirmado **e** esgotamento das etapas anteriores **e** requisito de volume ou disponibilidade que o desenho atual não cumpre. Crescimento hipotético sozinho não basta.

Cache e fila mudam autorização, consistência e regra de negócio. A Fase 0.3.2 já pede revisão arquitetural quando a tarefa introduz concorrência, fila, retry, cache compartilhado ou idempotência.

Não presumir microservices.

---

## 13. Estratégia de performance frontend

Integrar, sem duplicar:

- `frontend-design`: hierarquia, peso visual, fonte e imagem com propósito.
- `interface-review`: latência percebida, estados de carregamento, lista longa, layout que salta.
- Referência de CWV: LCP, INP, CLS; percentil 75 quando houver RUM.

Investigar: render desnecessário, request duplicado, bundle, split por rota, lazy de trecho pesado, virtualização de lista longa, paginação, imagem e fonte, responsividade.

Memoização (`memo`, `useMemo`, `useCallback`) só com custo observado ou lista grande e props estáveis. Compiler ou versão da stack do projeto prevalece sobre regra copiada.

Três classes de evidência:

| Classe | Exemplo | Uso |
|---|---|---|
| Laboratório | Lighthouse, profiler local | hipótese controlada; não é usuário real |
| Campo | RUM, CWV de produção | experiência real; exige dado existente |
| Exploratória | leitura de código, Network, re-render | risco estático |

Esta fase não executa Lighthouse nem Playwright. Fase futura só mede com ambiente local ou autorizado.

Não impor budget de 200 KB ou 300 KB. O budget, se existir, é do projeto.

---

## 14. Estratégia de performance e custos de agentes de IA

Aplicável a agentes com API, MCP, LangGraph ou ferramentas estruturadas. LangSmith, Langfuse e OpenTelemetry são exemplos de destino de telemetria, não dependência.

Medir, quando houver dado:

- latência total e por nó ou etapa;
- tokens de entrada e saída;
- chamadas ao modelo e às ferramentas;
- falhas e retries;
- custo por tarefa concluída;
- sucesso funcional, não só HTTP 200 do provedor.

Táticas proporcionais: contexto menor e seletivo (Fase 0.3.1); menos voltas de loop; teto de iteração; timeout; ferramenta em paralelo só quando independente; modelo menor só se a qualidade da tarefa se mantiver.

RAG e embedding só com corpus que a busca simples não cobre. Recuperação demais infla contexto e custo.

Cache:

- prompt/prefixo: útil quando o prefixo é estável;
- resposta: só com chave que isole usuário, permissão e versão do dado; invalidação explícita; conteúdo sensível fora do cache compartilhado;
- temperatura alta e dado vivo tornam cache de resposta inadequado.

Não reduzir qualidade, autorização ou segurança para baixar custo. Não logar prompt completo se contiver segredo ou dado pessoal.

Loops de agente: teto, critério de parada, e falha visível. Retry de ferramenta com efeito colateral exige idempotência.

A skill `langgraph` permanece adiada (Fase 0.3.2). O limite de ciclo já está no texto dela; a referência própria deve generalizar o limite para qualquer orquestração.

---

## 15. Estratégia de observabilidade

Proporcional à maturidade:

| Maturidade | Sinais mínimos |
|---|---|
| Script ou ferramenta local | log de erro com correlação simples; sem stack de vendor |
| API interna pequena | log estruturado; latência e erro por rota; health se houver processo longo |
| Serviço com usuário real | RED (taxa, erro, duração) e saturação; p50/p95/p99 se houver histograma; pool e fila se existirem |
| Dependência crítica | timeout, erro do dependente, circuit breaker só se a falha em cascata for risco real |
| Produção com plantão | SLI/SLO do requisito; alerta em sintoma; runbook curto |

Métricas candidatas, só quando o componente existe: throughput, taxa de erro, CPU, memória, pool, profundidade de fila, hit rate de cache.

Logs: estruturados; correlation/request id (já pedido em `api-patterns`); sem credencial, dado pessoal ou contexto sensível de agente.

Health versus readiness: health diz que o processo vive; readiness diz que pode receber tráfego. Não inventar endpoint se nada o consulta.

Não configurar Prometheus, Grafana, Datadog, LangSmith ou coletor nesta fase nem como obrigação do framework.

SLI/SLO/SLA vêm do produto. 99,9% não é default.

Incidente: correlacionar sinal, formular hipótese, só então mudar. `systematic-debugging` permanece o fluxo de causa; observabilidade fornece o sinal.

---

## 16. Proposta de testes de carga e benchmarks

Não instalar nem executar k6, Locust, pytest-benchmark, Lighthouse ou profiler nesta fase.

Quando um projeto pedir, o método é:

1. **Baseline** no ambiente combinado, com versão e dados descritos.
2. **Cenário reproduzível:** script versionado, dados sintéticos, seed.
3. **Volume e concorrência** tirados do requisito, não de `vus: 100` de exemplo.
4. **Aceitação** do projeto (latência, erro, saturação). Sem número universal.
5. **Limites de segurança:** teto de VUs, duração, abortar se erro ou saturação passar do combinado; nunca produção ou API de terceiro sem autorização escrita.
6. **Antes/depois** no mesmo cenário.
7. **Registro:** comando, ambiente, resultado, o que não foi testado.

Tipos: smoke → load → stress/spike/soak só se o risco pedir. Microbenchmark de função não substitui teste de carga de API. Lighthouse não substitui RUM.

Regressão de performance em CI só com ambiente estável e custo aceito. Falha de threshold não autoriza “otimizar” sem ler o resultado.

Credencial de teste: conta sintética, fora do Git.

---

## 17. Critérios de acionamento

### 17.1 Não acionar análise de performance

- Typo, texto, comentário, formatação.
- Mudança local sem efeito em I/O, consulta, render ou contrato.
- Pedido só de explicação.

### 17.2 Skill `performance-engineering`, sem subagent

- Relato de lentidão, timeout ou custo.
- Lista, busca ou relatório com volume incerto.
- Diff que adiciona consulta em loop, payload grande ou trabalho síncrono novo.
- Pedido explícito de otimizar, cachear ou “deixar escalável”.
- Frontend com lista longa, bundle ou interação lenta.
- Agente com loop, RAG ou muitas ferramentas.

### 17.3 Skill `observability`

- Serviço novo ou mudança de dependência.
- Pedido de log, métrica, alerta, health ou SLO.
- Incidente sem sinal suficiente.

### 17.4 Revisão arquitetural (já definida na 0.3.2)

Cache compartilhado, fila, retry, concorrência, idempotência. Performance não substitui `architect-reviewer`.

### 17.5 Subagent de performance — não criar agora

Skill sob demanda basta na primeira implementação. Reavaliar um único revisor somente leitura se, depois de uso real, a análise de gargalo em mudança grande competir com o contexto do agente principal. Description curta. Sem `Write`/`Edit`. Isolamento de tools **não** se presume.

Comparação:

| Critério | Skill sob demanda | Subagent revisor |
|---|---|---|
| Custo de contexto | corpo só quando a tarefa pede | lista de agents + sessão filha |
| Autoria | o principal mede e altera | só aponta, se isolamento existir |
| Tarefa trivial | não carrega | risco de delegação proativa, como no catálogo |
| Benefício | suficiente para o framework atual | só com evidência de uso |

### 17.6 Antes e depois da implementação

Antes: registrar riscos futuros no plano (`TAREFA_ATUAL.md` ou equivalente) **sem** implementar Redis, fila ou APM. Exemplo: “lista pode crescer; paginação no contrato; índice só se a consulta existir”.

Depois: se a mudança era de performance, exigir evidência proporcional. Sem ferramenta no ambiente, declarar limitação. `quality-gate` não aceita “ficou mais rápido” sem medição ou sem ressalva.

Aprovação humana: carga fora de ambiente local; mudança de SLO; shard/réplica; cache de dado pessoal.

---

## 18. Integração com os componentes anteriores

| Peça | Papel em performance |
|---|---|
| `task-planning` | volume, baseline, riscos futuros, o que não fazer agora |
| `architecture` / `architect-reviewer` | cache, fila, concorrência, fronteira |
| `database-design` | modelo; índice só com acesso conhecido |
| `api-design` (`api-patterns`) | paginação, payload, request id, timeout de contrato |
| `code-reviewer` | risco estático no diff; sem percentual inventado |
| `systematic-debugging` | lentidão é defeito com hipótese e evidência |
| `test-design` / `test-runner` | carga é suíte à parte; não misturar com unidade |
| `quality-gate` | sem evidência, não declarar ganho |
| `agent-security` | cache, log, tenant, prompt |
| `frontend-design` / `interface-review` | peso, estado de carga, lista, CWV como observação |
| Fase 0.3.1 | contexto e token; não reabrir memória externa |

`AGENTS.md` futuro, poucas linhas: não inventar medição; não otimizar sem necessidade; não logar segredo; carga só com autorização.

Rules: uma permanente curta para evidência e dado sensível. Glob só se um diretório do projeto tiver orçamento objetivo já versionado. Não colocar checklist de k6 em `alwaysApply`.

---

## 19. Ordem sugerida de implementação

Somente após aprovação humana. A Fase 0.3.8 não começa agora.

1. Frases curtas em `AGENTS.md` (quando essa fase chegar): evidência ≠ estimativa; risco futuro sem infraestrutura imediata; carga e profiler só com autorização.
2. Rules mínimas em `.cursor/rules/`, se `AGENTS.md` não bastar.
3. Adaptar a skill `performance-engineering` com referências seletivas (backend, banco, frontend, agente, carga). MIT/Apache conforme a origem do trecho reutilizado.
4. Adaptar a skill `observability`, proporcional, sem vendor obrigatório.
5. Integrar critérios da seção 17 a `task-planning`, `architecture`, `database-design`, `api-design`, `code-reviewer`, `quality-gate`, `frontend-design` e `agent-security`.
6. Exercitar numa tarefa trivial (não dispara) e numa tarefa com lista ou consulta (dispara skill; não executa carga).
7. Só então decidir se um revisor de performance somente leitura agrega, e testar isolamento na IDE.
8. Reavaliar skills de stack (React, Postgres avançado, k6 como ferramenta do projeto, LangSmith) quando um projeto real pedir.
9. Manter descartados: agents implementadores, commands, hooks, MCP Redis, stubs, duplicata Supabase, FID como métrica atual.

A ordem pressupõe as aprovações das fases 0.3.1 a 0.3.6.

---

## 20. Limitações da auditoria

1. A CLI `grok` continua ausente. Allowlist de tools, `permissionMode` e `mcpInheritance` não foram revalidados nesta IDE.
2. Context7 descreve principalmente a CLI Grok Build. Rules `.mdc` vêm da Fase 0.2 e da documentação Cursor.
3. Scripts, commands, hooks, mods e agents longos foram lidos de forma dirigida; `performance-profiler` (24 KB), `graphql-performance-optimizer` (28 KB) e `dynatrace-expert` (25 KB) não foram lidos linha a linha até o fim. Frontmatter, tools, description e trechos de processo bastaram para DESCARTAR.
4. Nenhum benchmark, profiler, Lighthouse, k6, Playwright ou SQL foi executado. Nenhuma afirmação de ganho foi medida.
5. A busca foi seletiva. Componentes com nomes opacos podem ter ficado de fora. Não há skill Locust nem OpenTelemetry genérica no recorte.
6. Bytes não são tokens.
7. `k6-load-testing` não declara `license` no frontmatter; o upstream não foi clonado.
8. Números de impacto nas rules Supabase (“100–1000x”) não foram reproduzidos.
9. `CHANGELOG.md` do Cursor Code ainda descreve só a Fase 0.2; as auditorias 0.3.x estão em `docs/`.
10. Esta auditoria não mede qualidade empírica das skills em sessão real.
11. Grafana MCP existe neste ambiente (`user-grafana`) e **não** foi consultado: a fase proíbe configurar observabilidade e não depende desse vendor.
12. Aplicabilidade a LangGraph, filas e bancos específicos foi avaliada por texto e acoplamento, não por execução.

---

## Encerramento

A Fase 0.3.7 está concluída no nível de auditoria. Nenhum componente foi instalado. Nenhum benchmark, teste de carga, profiler ou consulta a banco foi executado. O repositório externo permanece inalterado. A Fase 0.3.8 não foi iniciada. Aguardo aprovação.
