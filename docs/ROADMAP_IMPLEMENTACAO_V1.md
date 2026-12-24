# Roadmap de implementação do Cursor Code V1

**Fase:** 0.4.4  
**Data:** 24 de dezembro de 2026  
**Repositório de origem:** `/home/vipires/projetos/cursor_code`  
**Repositório de referência (somente consulta):** `/home/vipires/projetos/claude-code-templates`  
**Commit externo:** `51690ba21b6836720b2943f916703c399cfc338e`  
**Status:** roadmap aprovado. Fase 0 encerrada. Checkpoint G0 autorizado. Fase 1 autorizada após o G0. Fase 2 não autorizada.

Antecedentes: `docs/ARQUITETURA_CURSOR_CODE_V1.md`, `docs/CONSOLIDACAO_COMPONENTES_V1.md`, `docs/validacao/CONSOLIDACAO_VALIDACAO_EMPIRICA.md`, `docs/PROTOCOLO_VALIDACAO_EMPIRICA.md`, `docs/VALIDACAO_GROK_BUILD.md`, as oito auditorias da Fase 0.3, `README.md`, `CHANGELOG.md`.

Este documento transforma a arquitetura consolidada em um plano incremental. Não duplica a arquitetura. Não cria skill, subagent, rule, `AGENTS.md`, template, script, `LICENSE` nem instalador. Não altera classificações empíricas, protocolo, laboratório, repositório externo, MCP ou projetos consumidores.

A Fase 0.4.1 registrou que nenhum artefato externo entraria por cópia literal. A diretriz desta fase prevalece: **ADOTAR**, depois **ADAPTAR**, depois **CONSOLIDAR**, e só então **CRIAR**. A contribuição autoral principal permanece na integração, adaptação e validação.

---

## 1. Objetivo da V1

Entregar um harness modular, portátil e versionável de engenharia assistida por agentes, em Markdown, no qual:

- o agente principal orquestra;
- 17 skills entram sob demanda;
- 4 subagents existem como contrato condicional, com fallback no principal;
- a continuidade vive em arquivo;
- o quality gate exige evidência observável;
- a distribuição é cópia manual controlada.

A V1 está pronta quando os componentes definitivos existirem, tiverem sido validados de forma proporcional ao risco e puderem ser copiados para um projeto consumidor sem apagar o que já é local.

---

## 2. Escopo

### 2.1 Inventário

CORE: `task-planning`, `quality-gate`.

DOMAIN: `session-handoff`, `architecture`, `database-design`, `api-design`, `code-review`, `systematic-debugging`, `test-design`, `secure-coding`, `security-review`, `threat-modeling`, `agent-security`, `frontend-design`, `accessibility`, `performance-engineering`, `observability`.

Subagents condicionais: `architect-reviewer`, `code-reviewer`, `test-runner`, `security-reviewer`.

Também entram: `AGENTS.md` curto, templates, scripts de validação estrutural, documentação persistente da origem, `THIRD_PARTY_NOTICES.md`, `.cursor-code-version`, distribuição manual e validação em projeto controlado.

### 2.2 Premissas técnicas consultadas

Context7 disponível nesta fase.

| Biblioteca | O que confirmou | Limite |
|---|---|---|
| `/xai-org/grok-build` | `SKILL.md` com `name`, `description`, `when-to-use`, `disable-model-invocation`, `user-invocable`, `license`, `metadata`; gatilho por `description` e `when-to-use`; agents com `tools`, `disallowedTools`, `mcpInheritance`; `spawn_subagent` | descreve a CLI; a IDE 3.35.19 já divergiu em vários pontos |
| `/llmstxt/cursor_llms-full_txt` | `AGENTS.md` na raiz; rules `.mdc` com `description`, `globs`, `alwaysApply` | não descreve isolamento desta IDE |
| `/cursor/plugins` | skills com `name` e `description`; agents com `name` e `description`; `disable-model-invocation` | layout de plugin diferente do layout aprovado da V1 |

Onde CLI e IDE divergirem, prevalece a observação da IDE. Frontmatter não é fronteira de segurança. Description não garante seletividade (E16 REPROVADO).

Limites documentados da CLI (nome 64, description 1024, frontmatter 4096 bytes) são disciplina de escrita. A IDE não foi medida nesses tetos. Este roadmap não inventa limite de tokens ou de linhas do corpo.

---

## 3. Exclusões

Fora desta fase e da V1, salvo aprovação humana nova:

- implementação nesta Fase 0.4.4;
- skill de stack, quinto reviewer, orchestrator, motor de workflow, memória externa, hook automático;
- instalador, manifesto completo, symlink, submodule;
- paralelismo e worktree;
- `.grok/`, `.claude/`, `.cursor/commands/`;
- rules `.grok` e `AGENTS.md` aninhado;
- Playwright, Context7, k6, Postgres ou qualquer vendor como obrigação do consumidor;
- distribuição de auditorias e `docs/validacao/` no payload;
- `LICENSE` antes da decisão humana;
- novos experimentos E1–E18 ou C1–C4;
- alteração de Leozera 2.0, Guildo, laboratório ou repositório externo;
- commit, push ou publicação.

---

## 4. Matriz de reaproveitamento

Consulta seletiva no commit `51690ba2`. Caminhos abaixo são os caminhos reais no repositório externo. A licença MIT do repositório **não** resolve sozinha as obrigações de cada pasta.

Classificação desta matriz: **ADOTAR**, **ADAPTAR**, **CONSOLIDAR**, **CRIAR**. Isso não reabre as classes ADIAR/DESCARTAR das auditorias.

Nenhum dos 21 componentes está apto a **ADOTAR** sem alteração: cada um depende de caminho Claude, ferramenta não comprovada, gatilho incompatível, recomendação insegura, licença incompleta ou responsabilidade já consolidada na V1.

Quando a licença ou a origem estiver indefinida, a cópia literal fica **não autorizada** até resolver a pendência. Inspiração conceitual continua permitida, com registro de origem.

### 4.1 Contagem

| Classe | Quantidade | Componentes |
|---|---:|---|
| ADOTAR | 0 | — |
| ADAPTAR | 9 | `session-handoff`, `database-design`, `api-design`, `code-review`, `systematic-debugging`, `threat-modeling`, `accessibility`, `architect-reviewer`, `test-runner` |
| CONSOLIDAR | 11 | `task-planning`, `quality-gate`, `architecture`, `test-design`, `secure-coding`, `security-review`, `agent-security`, `frontend-design`, `performance-engineering`, `observability`, `code-reviewer` |
| CRIAR | 1 | `security-reviewer` |

Leitura qualitativa, sem percentual de economia: 20 dos 21 componentes partem de material já auditado. O único CRIAR é o subagent `security-reviewer`, porque não há agent externo compatível. `quality-gate` e `agent-security` também não têm skill homônima no catálogo; o conhecimento útil existe em componentes vizinhos e por isso a classe é CONSOLIDAR, com texto original de integração.

### 4.2 Skills

#### `task-planning` — CONSOLIDAR — esforço alto

| Campo | Valor |
|---|---|
| Originais | `concise-planning`; `planning-with-files` (productivity); `ai-maestro/planning`; `requirements-clarity`; `brainstorming` só o “ler antes de perguntar” |
| Caminhos | `cli-tool/components/skills/productivity/concise-planning/SKILL.md`; `cli-tool/components/skills/productivity/planning-with-files/`; `cli-tool/components/skills/ai-maestro/planning/SKILL.md`; `cli-tool/components/skills/productivity/requirements-clarity/SKILL.md`; `cli-tool/components/skills/development/brainstorming/` |
| Auditoria | 0.3.1; requisitos em 0.3.2; tracking consolidado na 0.4.1 |
| Origem e licença | MIT do repositório; `brainstorming` MIT, Copyright (c) 2025 Jesse Vincent |
| Reaproveitável | plano curto; persistência em disco; critérios de aceitação; fora de escopo; YAGNI/KISS; não perguntar o que o repositório já responde |
| Adaptações | um arquivo `docs/trabalho/TAREFA_ATUAL.md`; absorver tracking; sem hooks, scripts, `CLAUDE_PLUGIN_ROOT`, três arquivos na raiz, score 0–100 ou `docs/prds/`; não varrer `docs/` |
| Original necessário | contrato V1 do arquivo da tarefa; classificação de faixa; ponteiros para skills seguintes sem carregá-las |
| Dependências | template `templates/tarefa-atual.md`; `AGENTS.md` |
| Justificativa | nenhum original sozinho cobre plano, progresso e requisitos no layout aprovado; hooks e três arquivos impedem adoção |

#### `quality-gate` — CONSOLIDAR — esforço médio

| Campo | Valor |
|---|---|
| Originais | `verification-before-completion`; `lint-and-validate`; `test-detect` |
| Caminhos | `cli-tool/components/skills/development/verification-before-completion/SKILL.md`; `cli-tool/components/skills/development/lint-and-validate/`; `cli-tool/components/skills/development/test-detect/SKILL.md` |
| Auditoria | 0.3.3; 0.3.4; política 0.3.8 e 0.4.3.6 |
| Origem e licença | MIT do repositório; sem `LICENSE` próprio nas pastas |
| Reaproveitável | evidência antes de “concluído”; detectar ferramenta já configurada; não instalar; exit e saída como verdade |
| Adaptações | sem `--fix`; sem `npx` que baixe pacote; sem “ALWAYS” acusatório; sem skill `quality-gate` homônima no catálogo externo |
| Original necessário | estados aprovado / reprovado / não executado / não aplicável / bloqueado; P0–P3; teto de duas rodadas; distinção entre exit exibido e metadado interno |
| Dependências | `AGENTS.md`; evidências da tarefa; comandos do projeto |
| Justificativa | não existe skill madura com este nome; o consolidador da V1 combina três peças e a política empírica do E14 |

Cópia literal de `lint-and-validate` e `test-detect` fica bloqueada até confirmar aviso MIT da pasta, se houver trecho substancial. A política do gate é original da V1.

#### `session-handoff` — ADAPTAR — esforço médio

| Campo | Valor |
|---|---|
| Original | `session-handoff` |
| Caminho | `cli-tool/components/skills/enterprise-communication/session-handoff/` |
| Auditoria | 0.3.1 |
| Origem e licença | MIT do repositório; sem `LICENSE` na pasta |
| Reaproveitável | modos criar/retomar; checklist de passagem; recusa de segredo; template e resume-checklist como base |
| Adaptações | `disable-model-invocation: true`; destino `docs/handoffs/`; apontar para `TAREFA_ATUAL.md` sem recopiar o plano; remover scripts Python, evals, `.claude/handoffs/` e description de 642 caracteres se o gatilho automático deixar de ser necessário |
| Original necessário | regra “recuperar ≠ autorizar”; continuidade independente de compactação |
| Dependências | `task-planning`; template `templates/handoff.md` |
| Justificativa | o fluxo é o certo; a árvore (~83 KB na auditoria) e os scripts não entram |

#### `architecture` — CONSOLIDAR — esforço médio

| Campo | Valor |
|---|---|
| Originais | `architecture`; critério de ADR de `architecture-decision-records` |
| Caminhos | `cli-tool/components/skills/development/architecture/`; `cli-tool/components/skills/development/architecture-decision-records/SKILL.md` |
| Auditoria | 0.3.2 |
| Origem e licença | MIT do repositório |
| Reaproveitável | leitura seletiva; trade-off; simplicidade; quando registrar ADR |
| Adaptações | remover `allowed-tools` Claude; ADR em `docs/DECISOES.md` ou `templates/adr.md`; não duplicar o plano; aprovação se a decisão for difícil de reverter; não carregar banco/API por associação |
| Original necessário | integração com `TAREFA_ATUAL.md` e com o fallback do `architect-reviewer` |
| Dependências | template ADR; `task-planning` só para gravar a decisão da tarefa |
| Justificativa | o núcleo de `architecture` é curto e útil; o ciclo completo de ADR está na skill irmã e não deve virar skill extra |

#### `database-design` — ADAPTAR — esforço baixo

| Campo | Valor |
|---|---|
| Original | `database-design` |
| Caminho | `cli-tool/components/skills/development/database-design/` |
| Auditoria | 0.3.2 |
| Origem e licença | MIT do repositório |
| Reaproveitável | leitura seletiva; “não defaultar PostgreSQL”; schema, índice de desenho, migration expand/contract |
| Adaptações | remover `scripts/schema_validator.py`; seguir o ORM do projeto; `optimization.md` só se a tarefa for tuning, senão apontar `performance-engineering` |
| Original necessário | impacto de dado pessoal e tenant; independência de stack |
| Dependências | nenhuma obrigatória |
| Justificativa | skill pequena e alinhada; script e `allowed-tools` impedem adoção |

#### `api-design` — ADAPTAR — esforço médio

| Campo | Valor |
|---|---|
| Original | `api-patterns` |
| Caminho | `cli-tool/components/skills/development/api-patterns/` |
| Auditoria | 0.3.2; lista API em 0.3.5 |
| Origem e licença | MIT do repositório |
| Reaproveitável | mapa seletivo REST/auth/versionamento/paginação; contratos; erros |
| Adaptações | renomear para `api-design`; remover `scripts/api_validator.py`; `security-testing.md` vira critério de desenho, sem teste ofensivo; sem skill por estilo |
| Original necessário | authn/authz no contrato; idempotência; nome interno já aprovado |
| Dependências | nenhuma obrigatória |
| Justificativa | o mapa seletivo é o melhor candidato; o nome V1 já foi aprovado |

#### `code-review` — ADAPTAR — esforço médio

| Campo | Valor |
|---|---|
| Original | skill `development/code-reviewer` |
| Caminho | `cli-tool/components/skills/development/code-reviewer/` |
| Auditoria | 0.3.3 |
| Origem e licença | MIT no frontmatter |
| Reaproveitável | escopo pelo diff; prova de cada achado; cenário de falha; nits limitados; relatório vazio válido; `references/bug-patterns.md` sob demanda |
| Adaptações | nome `code-review` para não colidir com o agent; P0–P3; cruzar aceitação; sem `gh pr` por padrão; description sem “MUST” |
| Original necessário | fallback do principal enquanto o subagent não for isolado |
| Dependências | diff; aceitação em `TAREFA_ATUAL.md` quando houver tarefa acompanhada |
| Justificativa | é o melhor procedimento de review do catálogo; o nome e a escala de severidade precisam mudar |

#### `systematic-debugging` — ADAPTAR — esforço baixo

| Campo | Valor |
|---|---|
| Original | `systematic-debugging` |
| Caminho | `cli-tool/components/skills/development/systematic-debugging/` |
| Auditoria | 0.3.3 |
| Origem e licença | MIT, Copyright (c) 2025 Jesse Vincent; `LICENSE` na pasta; origem `obra/superpowers` |
| Reaproveitável | quatro fases; uma hipótese; reprodução; teto de tentativas; referências de causa raiz |
| Adaptações | remover “MUST” universal; sem `scripts/find-polluter.sh` na V1; exemplos independentes de Node |
| Original necessário | fronteira com `performance-engineering` quando o sintoma for tempo ou custo |
| Dependências | nenhuma |
| Justificativa | texto de alta qualidade; gatilho e script impedem cópia literal |

#### `test-design` — CONSOLIDAR — esforço médio

| Campo | Valor |
|---|---|
| Originais | `test-driven-development`; `writing-good-tests`; ideias de `generate-tests`; detecção de suíte compartilhada com `test-detect` |
| Caminhos | `cli-tool/components/skills/development/test-driven-development/`; `cli-tool/components/skills/development/test-driven-development/references/writing-good-tests.md`; `cli-tool/components/commands/testing/generate-tests.md`; `cli-tool/components/skills/development/test-detect/SKILL.md` |
| Auditoria | 0.3.4; consolidação 0.4.1 |
| Origem e licença | TDD MIT, Jesse Vincent, `obra/superpowers` @ `22f0b463e7a5e579904dd6211a520321035526f7`; demais MIT do repositório |
| Reaproveitável | ciclo vermelho-verde proporcional; qualidade do teste; cenários a partir da aceitação |
| Adaptações | TDD não é skill própria; sem “MUST before any production code”; exceções trivial/exploratório/visual/config; runner = o do projeto |
| Original necessário | escolha de nível de teste; regressão de bug; recusa de meta percentual |
| Dependências | aceitação; referência compartilhada de suíte com `quality-gate` |
| Justificativa | a 0.4.1 já consolidou TDD; o command `generate-tests` não é o veículo da V1 |

#### `secure-coding` — CONSOLIDAR — esforço médio

| Campo | Valor |
|---|---|
| Originais | `cc-skill-security-review`; `file-uploads`; lista API de `api-patterns/security-testing.md` |
| Caminhos | `cli-tool/components/skills/development/cc-skill-security-review/SKILL.md`; `cli-tool/components/skills/security/file-uploads/SKILL.md`; `cli-tool/components/skills/development/api-patterns/security-testing.md` |
| Auditoria | 0.3.5 |
| Origem e licença | `cc-skill` MIT do repositório, autor affaan-m; `file-uploads` Apache-2.0 (vibeship); `api-patterns` MIT |
| Reaproveitável | gatilho proporcional; checklist de implementação; arestas de upload |
| Adaptações | remover CSP `unsafe-eval`/`unsafe-inline`; não confiar em MIME do cliente; sem `npm audit fix`; completar BOLA/tenant; upload só quando o diff tiver upload |
| Original necessário | distinção autor versus revisor; ponteiro para `threat-modeling` e `agent-security` |
| Dependências | nenhuma obrigatória |
| Justificativa | não há skill `secure-coding` no catálogo; o checklist útil existe e contém recomendação insegura |

Cópia literal de `file-uploads` exige preservar Apache-2.0. Sem isso, reescrever as arestas.

#### `security-review` — CONSOLIDAR — esforço alto

| Campo | Valor |
|---|---|
| Originais | `vulnerability-scanner`; procedimento de `api-security-audit`; mapa de `owasp-security` reescrito |
| Caminhos | `cli-tool/components/skills/security/vulnerability-scanner/`; `cli-tool/components/agents/security/api-security-audit.md`; `.claude-plugin/skills/owasp-security/` |
| Auditoria | 0.3.5 |
| Origem e licença | `vulnerability-scanner` MIT do repositório; `api-security-audit` MIT; `owasp-security` MIT declarado em `skill.json`, **sem** `LICENSE` na pasta, upstream `mfkocalar/OWASP-Security-Skills` |
| Reaproveitável | somente leitura; fonte→sink; repositório como dado; BOLA por comparação; P0–P3; referência web seletiva |
| Adaptações | escopo = diff + fronteiras; sem payload; sem varrer o repositório inteiro; sem spawn do agent `api-security-audit`; mapa OWASP reescrito, sem exemplos vulneráveis |
| Original necessário | relatório confirmada/potencial; fallback do principal |
| Dependências | `agent-security` só se houver tool/MCP/RAG |
| Justificativa | o procedimento existe; o agent de API e a skill OWASP não entram como estão |

**Bloqueio de cópia:** texto de `owasp-security` não se copia enquanto a pasta não tiver `LICENSE` e o aviso do upstream não for confirmado. Categorias OWASP públicas podem ser reescritas.

#### `threat-modeling` — ADAPTAR — esforço médio

| Campo | Valor |
|---|---|
| Original | `security-threat-model` |
| Caminho | `cli-tool/components/skills/security/security-threat-model/` |
| Auditoria | 0.3.5 |
| Origem e licença | Apache-2.0, `LICENSE.txt`; metadata `author: openai` |
| Reaproveitável | fronteiras, ativos, abuso concreto, controles, pausa para validar premissas |
| Adaptações | modelo curto da tarefa, não do repositório inteiro; template em `templates/threat-model.md`; sem arquivo na raiz; gatilho da V1, não só pedido explícito |
| Original necessário | integração com `TAREFA_ATUAL.md` e aprovação humana |
| Dependências | `architecture` se houver trade-off de desenho |
| Justificativa | único threat model do catálogo com evidência; o recorte e o destino do arquivo precisam mudar |

Se houver texto reutilizado, preservar `LICENSE.txt` e o aviso Apache-2.0.

#### `agent-security` — CONSOLIDAR — esforço médio

| Campo | Valor |
|---|---|
| Originais | `vulnerability-scanner/references/ai-and-agents.md`; seção de agentes de `owasp-security` |
| Caminhos | `cli-tool/components/skills/security/vulnerability-scanner/references/ai-and-agents.md`; `.claude-plugin/skills/owasp-security/SKILL.md` |
| Auditoria | 0.3.5 |
| Origem e licença | MIT do repositório na referência; owasp pendente |
| Reaproveitável | dado versus instrução; autorização na ferramenta; teto de loop; prompt não é fronteira |
| Adaptações | skill própria com gatilho estreito; sem UltraProbe; sem IDs AG01–AG10 não oficiais |
| Original necessário | proteção do próprio Cursor Code; recusa de skill que execute ação sem controle determinístico |
| Dependências | `secure-coding` para input e segredo |
| Justificativa | não há skill `agent-security` no catálogo; o conhecimento está em referência e mapa, não em componente adotável |

Cópia literal da seção owasp permanece bloqueada. A referência `ai-and-agents.md` pode ser adaptada com aviso MIT, após confirmar que a pasta `vulnerability-scanner` não tem obrigação extra.

#### `frontend-design` — CONSOLIDAR — esforço alto

| Campo | Valor |
|---|---|
| Originais | `frontend-design`; estados de `react-ui-patterns`; inspeção de `web-design-reviewer`; crítica de `ui-ux-designer` sem copiar o agent |
| Caminhos | `cli-tool/components/skills/creative-design/frontend-design/`; `cli-tool/components/skills/development/react-ui-patterns/SKILL.md`; `cli-tool/components/commands/design/web-design-reviewer.md`; `cli-tool/components/agents/development-team/ui-ux-designer.md` |
| Auditoria | 0.3.6 |
| Origem e licença | `frontend-design` Apache-2.0, `LICENSE.txt` sem copyright preenchido; `react-ui-patterns` MIT do repositório; `ui-ux-designer` CC-BY-4.0 — **não reutilizar texto** |
| Reaproveitável | plano antes do código; contenção; estados de UI; viewports; ler o sistema existente |
| Adaptações | continuidade visual acima de identidade distinta; sem hero obrigatório; screenshot não é prova; estados independentes de React; revisão visual em `references/interface-review.md` |
| Original necessário | critérios da seção 12 da auditoria 0.3.6; independência de stack |
| Dependências | `accessibility` se o componente for interativo |
| Justificativa | a 0.4.1 consolidou `interface-review`; o texto original empurra estética de catálogo |

Cópia literal de `frontend-design` exige preservar Apache-2.0. Texto CC-BY de `ui-ux-designer` fica de fora.

#### `accessibility` — ADAPTAR — esforço médio

| Campo | Valor |
|---|---|
| Original | `development/accessibility` |
| Caminho | `cli-tool/components/skills/development/accessibility/` |
| Auditoria | 0.3.6 |
| Origem e licença | MIT; `metadata.author: web-quality-skills` |
| Reaproveitável | semântica, teclado, foco, contraste, formulário, exemplos concretos |
| Adaptações | WCAG 2.2; remover 4.1.1 como requisito atual; incluir 2.4.11, 2.5.7, 2.5.8, 3.3.8; sem `npx`/instalação; sem declaração de conformidade |
| Original necessário | três camadas: recomendação, ferramenta do projeto, validação manual |
| Dependências | `frontend-design` quando houver mudança visual |
| Justificativa | melhor base do catálogo; WCAG 2.1 e instalação impedem adoção |

#### `performance-engineering` — CONSOLIDAR — esforço alto

| Campo | Valor |
|---|---|
| Originais | `performance-profiling`; `performance-optimizer`; método de `k6-load-testing`; `core-web-vitals`; `postgres-best-practices` só se o projeto for Postgres |
| Caminhos | `cli-tool/components/skills/development/performance-profiling/`; `cli-tool/components/skills/productivity/performance-optimizer/SKILL.md`; `cli-tool/components/skills/development/k6-load-testing/SKILL.md`; `cli-tool/components/skills/development/core-web-vitals/`; `cli-tool/components/skills/development/postgres-best-practices/` |
| Auditoria | 0.3.7 |
| Origem e licença | profiling/optimizer MIT do repositório, sem `license` no frontmatter; CWV MIT; Postgres MIT, Supabase; **k6 sem `license` no frontmatter** |
| Reaproveitável | medir antes de otimizar; baseline; N+1; CWV com INP; distinção lab/campo |
| Adaptações | sem script Lighthouse; sem limites universais; sem instalar k6; Postgres nunca como `AGENTS.md` de 45 KB; referências seletivas |
| Original necessário | skill única independente de vendor; recusa de otimização prematura |
| Dependências | nenhuma carga automática |
| Justificativa | a V1 tem uma skill; o catálogo espalha o processo em cinco peças |

**Bloqueio de cópia:** texto de `k6-load-testing` não se copia até confirmar licença. Método (smoke/load/stress) pode ser reescrito.

#### `observability` — CONSOLIDAR — esforço médio

| Campo | Valor |
|---|---|
| Originais | princípios de `observability-engineer`; ideias de `monitoring-specialist` |
| Caminhos | `cli-tool/components/skills/development/observability-engineer/SKILL.md`; `cli-tool/components/agents/devops-infrastructure/monitoring-specialist.md` |
| Auditoria | 0.3.7 |
| Origem e licença | MIT do repositório alegado; `observability-engineer` **sem** `license` no frontmatter |
| Reaproveitável | quando usar / quando não usar; não logar segredo; quatro sinais; RED/USE; alerta com pouco ruído |
| Adaptações | sem persona enterprise; sem Prometheus/Grafana/Datadog como default; agent `monitoring-specialist` não entra |
| Original necessário | maturidade do projeto define o sinal; skill curta própria |
| Dependências | nenhuma de vendor |
| Justificativa | a auditoria já disse que o texto atual não entra; só os princípios |

**Bloqueio de cópia:** texto de `observability-engineer` não se copia enquanto a licença da pasta não for confirmada.

### 4.3 Subagents

Os quatro arquivos podem ser implementados como contrato de delegação futura. A existência do arquivo **não** autoriza spawn padrão. Fallback vigente: principal + skill. Isolamento técnico não comprovado.

#### `architect-reviewer` — ADAPTAR — esforço médio

| Campo | Valor |
|---|---|
| Original | agent `architect-reviewer` |
| Caminho | `cli-tool/components/agents/development-tools/architect-reviewer.md` |
| Auditoria | 0.3.2 |
| Origem e licença | MIT do repositório |
| Reaproveitável | revisão macro; veredito Proceed / Proceed with changes / Revisit; não inventar números |
| Adaptações | description de 3399 caracteres e `<example>` saem; tools com nomes da IDE, sem tratar allowlist como isolamento; sem “Use PROACTIVELY”; sem microservices como default |
| Original necessário | contrato de retorno V1; fallback `architecture` |
| Dependências | skill `architecture` |
| Justificativa | melhor agent de arquitetura do catálogo; description e tools impedem adoção |

#### `code-reviewer` — CONSOLIDAR — esforço médio

| Campo | Valor |
|---|---|
| Originais | procedimento da skill `development/code-reviewer`; agent `development-tools/code-reviewer` só como veículo a reescrever |
| Caminhos | `cli-tool/components/skills/development/code-reviewer/`; `cli-tool/components/agents/development-tools/code-reviewer.md` |
| Auditoria | 0.3.3 |
| Origem e licença | skill MIT; agent MIT do repositório |
| Reaproveitável | o procedimento da skill; o nome do agent |
| Adaptações | o agent original tem `Write`, `Edit`, `Bash` e description de 2823 caracteres; o corpo passa a ser o da skill `code-review` |
| Original necessário | contrato condicional; conferência de diff pelo principal |
| Dependências | skill `code-review` |
| Justificativa | o agent atual é o veículo errado; a skill é o conteúdo certo |

#### `test-runner` — ADAPTAR — esforço médio

| Campo | Valor |
|---|---|
| Original | `test-runner` |
| Caminho | `cli-tool/components/agents/development-team/test-runner.md` |
| Auditoria | 0.3.4 |
| Origem e licença | MIT do repositório |
| Reaproveitável | não editar; não afrouxar assertion; exit como verdade; distinguir flake |
| Adaptações | description de 2203 caracteres e `<example>` saem; sem `WebFetch`/`WebSearch`/`TodoWrite`; sem `model: sonnet`; sem “Use PROACTIVELY”; sem instalar |
| Original necessário | fallback: o principal executa o comando do projeto |
| Dependências | suíte já configurada; `quality-gate` consolida, o runner não declara entrega |
| Justificativa | melhor agent de execução do recorte; description e tools extras impedem adoção |

#### `security-reviewer` — CRIAR — esforço médio

| Campo | Valor |
|---|---|
| Original | **não há agent compatível**. `se-security-reviewer` e `ad-security-reviewer` foram DESCARTADOS. `api-security-audit` contribui só procedimento, já absorvido por `security-review` |
| Caminho | nenhum caminho de agent selecionado para adoção |
| Auditoria | 0.3.5 |
| Origem e licença | componente próprio; procedimento herdado da skill `security-review` |
| Reaproveitável | o procedimento da skill `security-review`, não um agent externo |
| Adaptações | não copiar agents descartados |
| Original necessário | arquivo `.cursor/agents/security-reviewer.md` com description curta, contrato de retorno, fallback `security-review` |
| Dependências | skill `security-review` |
| Justificativa | a auditoria pediu **um** reviewer próprio; o catálogo não oferece agent somente leitura aceitável |

### 4.4 Componentes sem correspondência externa

| Componente V1 | Correspondência |
|---|---|
| `quality-gate` | não há skill com este nome; consolidar vizinhos |
| `agent-security` | não há skill com este nome; consolidar referências |
| `security-reviewer` | não há agent compatível; criar |
| `AGENTS.md` da V1 | texto original curto; não copiar `AGENTS.md` de 45 KB do Postgres |
| templates, scripts, notices | originais da V1 |

---

## 5. Matriz de dependências

Distinguir **implementação** (o que precisa existir para escrever o componente) de **utilização** (o que a tarefa carrega em runtime). Nenhuma skill de domínio precisa estar carregada para outra existir.

### 5.1 Pré-requisitos obrigatórios de implementação

| Componente | Precisa existir antes |
|---|---|
| qualquer skill | layout `.agents/skills/`; contrato comum; `AGENTS.md` curto |
| `task-planning` | `templates/tarefa-atual.md` |
| `session-handoff` | `task-planning`; `templates/handoff.md` |
| `quality-gate` | `AGENTS.md` com a política textual; `templates/quality-gate.md` |
| `architecture` | `templates/adr.md` |
| `threat-modeling` | `templates/threat-model.md` |
| `code-reviewer` | skill `code-review` |
| `architect-reviewer` | skill `architecture` |
| `security-reviewer` | skill `security-review` |
| `test-runner` | `quality-gate` e detecção de suíte |
| distribuição | payload completo; notices; versão |

### 5.2 Dependências de utilização

| De | Obrigatória em runtime | Opcional |
|---|---|---|
| `session-handoff` | `TAREFA_ATUAL.md` | Git resumido |
| `quality-gate` | evidências produzidas | skills de domínio já usadas |
| `code-review` | diff | aceitação da tarefa |
| `security-review` | diff e fronteiras | `agent-security` |
| `frontend-design` | UI existente | `accessibility` |
| `architecture` | — | `database-design`, `api-design`, `threat-modeling` |
| subagents | pedido explícito ou decisão humana | skill correspondente |

### 5.3 Independentes entre si

`systematic-debugging`, `observability`, `session-handoff` (depois do núcleo), `accessibility`, `database-design`, `api-design` — cada uma dispara pelo próprio gatilho.

### 5.4 Responsabilidades compartilhadas

- Estado da tarefa: `task-planning` grava; as demais leem.
- Evidência: domínio produz; `quality-gate` consolida.
- Revisão: skill no principal; subagent só se um dia a delegação for autorizada.
- Segurança crítica: `AGENTS.md` + leitura nominativa; não depende do gatilho automático.

### 5.5 Risco circular

Evitar:

- `quality-gate` mandar `test-design` redesenhar a suíte;
- `code-review` chamar `quality-gate` para se autoaprovar;
- subagent spawnar outro reviewer por padrão;
- skill mandar reler `AGENTS.md` inteiro;
- dogfooding usar componente não aprovado como única garantia da própria implementação.

### 5.6 Ordens

| Ordem | Sequência |
|---|---|
| Implementação | fundação → núcleo → arquitetura/contratos → qualidade/testes → segurança → frontend/a11y → performance/observabilidade → subagents → integração |
| Integração | `AGENTS.md` + CORE + handoff; depois cada bloco de domínio; subagents por último; payload no consumidor só no fim |
| Validação | estrutural a cada fase; descoberta após o núcleo e após o catálogo de 17; comportamental proporcional; A/B só com componentes definitivos |

---

## 6. Sequência

A proposta inicial de nove blocos foi mantida. Não há dependência técnica que justifique inverter segurança e frontend, nem antecipar subagents. `quality-gate` sobe para o núcleo, e não espera o fim dos domínios: o E14 mostrou que a política de evidência precisa existir cedo, e o dogfooding depende dela.

Ajustes em relação à ordem preliminar da 0.4.1:

- `quality-gate` entra no núcleo, junto com `task-planning`, porque a conclusão com evidência é CORE.
- Subagents ficam depois das skills correspondentes e **não** dependem de reabrir E5/E6/E10/E17 nesta V1; o fallback já está decidido na arquitetura, sujeito a confirmação humana.
- Validação de descoberta das 17 skills ocorre quando o catálogo existir, sem repetir a bateria E1–E18.

Não fragmentar em uma fase por skill. Cada fase abaixo é uma unidade de aprovação.

---

## 7. Contrato comum das skills

Toda skill definitiva:

- vive em `.agents/skills/<nome>/SKILL.md`;
- frontmatter: `name`, `description`; `when-to-use` só se acrescentar gatilho distinto; `disable-model-invocation: true` só em `session-handoff`; `license` e `metadata` com origem, commit, caminhos e tipo de adaptação;
- `description` diz o que faz, quando usar e quando não usar; sem `<example>`;
- corpo: procedimento, entradas, saídas, limites, falhas;
- `references/` só quando o procedimento mandar ler **aquele** arquivo;
- preserva instruções, exemplos e referências úteis do original quando a licença permitir;
- não redefine política do `AGENTS.md`;
- não duplica checklist já presente em outra skill.

Validação de cada skill: descoberta no catálogo; acionamento pertinente; tentativa de acionamento indevido; o principal ignora procedimento fora de escopo; verificação crítica não depende só do gatilho. Descriptions com exclusão **não** são tratadas como solução comprovada de seletividade.

Não padronizar a ponto de apagar conhecimento útil do original.

---

## 8. Contrato comum dos subagents

- arquivos em `.cursor/agents/`;
- description curta, sem `<example>`;
- entrada mínima: objetivo, recorte, o que não fazer;
- retorno: resumo, achados, P0–P3, evidência, limitações, status, arquivos alterados;
- principal confere o diff;
- fallback: principal + skill pertinente;
- sequencial; sem paralelismo;
- não presumir isolamento de escrita, contexto ou MCP;
- frontmatter `tools` / `permissionMode` / `mcpInheritance` pode ser escrito como documentação de intenção, **não** como garantia.

Uso padrão na V1: **não spawnar**. Os arquivos existem para contrato futuro e para validação comportamental restrita, se o humano autorizar um ensaio pontual. Sem essa autorização, a fase de subagents entrega arquivos + fallback documentado.

---

## 9. Fases e subfases

Cada fase termina em estado verificável. Criar arquivo não conclui a fase.

Aprovação humana: uma por fase, no aceite da unidade. Dentro de uma fase já autorizada, alteração trivial não pede nova cerimônia. Mudança de escopo, P0/P1 residual ou ação destrutiva pedem aprovação explícita. Silêncio não aprova.

### Fase 1 — Fundação do framework

- **Objetivo:** criar o esqueleto utilizável, ainda sem as 17 skills.
- **Escopo:** diretórios; `AGENTS.md` curto; templates; `docs/DECISOES.md`; `scripts/` e `tests/` estruturais iniciais; `.cursor-code-version`; esqueleto de `THIRD_PARTY_NOTICES.md`; `.gitignore` já existente revisado só se faltar regra do payload.
- **Componentes:** políticas e artefatos de suporte. Nenhuma skill. Nenhum subagent.
- **Externos:** nenhum copiado. `AGENTS.md` é original.
- **Adaptações:** nenhuma de componente externo.
- **Dependências:** aprovação humana deste roadmap; checkpoint documental recomendado.
- **Arquivos previstos:** `AGENTS.md`; `templates/tarefa-atual.md`; `templates/handoff.md`; `templates/delegacao.md`; `templates/quality-gate.md`; `templates/adr.md`; `templates/threat-model.md`; `templates/agents-consumidor.md`; `docs/DECISOES.md`; `docs/trabalho/.gitkeep`; `docs/handoffs/.gitkeep`; `scripts/validate_structure.py` (nome candidato); `tests/`; `.cursor-code-version`; `THIRD_PARTY_NOTICES.md`; diretórios vazios `.agents/skills/`, `.cursor/agents/`, `.cursor/rules/`.
- **Atividades:** redigir `AGENTS.md` com as frases da arquitetura, seção 9.1; templates estáveis; validador que ainda aceita catálogo vazio; registrar decisões pendentes em `docs/DECISOES.md` sem convertê-las em autorização.
- **Aceite:** estrutura presente; `AGENTS.md` carrega na raiz; nenhum skill/agent definitivo; validador estrutural executa e falha se faltar arquivo obrigatório da fundação; README/CHANGELOG da fase atualizados na própria Fase 1, não agora.
- **Testes:** estrutura; `AGENTS.md` curto; templates sem segredo; ausência de `.grok/` definitivo.
- **Integração:** sessão nova reconhece `AGENTS.md`; não varrer `docs/`.
- **Riscos:** `AGENTS.md` inflar; rule permanente criada cedo demais.
- **Alternativa:** se `AGENTS.md` não bastar em uso real posterior, só então avaliar `framework.mdc`.
- **Entregáveis:** fundação no disco; relatório da Fase 1.
- **Bloqueio:** roadmap não aprovado; pedido de criar `LICENSE`; pedido de implementar skills nesta fase.
- **Aprovação humana:** sim, para iniciar e para encerrar.

### Fase 2 — Núcleo operacional e context engineering

- **Objetivo:** o framework já planeja, registra evidência e faz handoff.
- **Escopo:** `task-planning`, `quality-gate`, `session-handoff`.
- **Externos:** os da matriz, seções 4.2.
- **Adaptações:** consolidar planejamento; gate a partir dos três vizinhos; handoff manual.
- **Dependências:** Fase 1.
- **Arquivos previstos:** `.agents/skills/task-planning/`; `.agents/skills/quality-gate/`; `.agents/skills/session-handoff/`; referências `requirements.md` e `project-tools.md` se o procedimento pedir.
- **Atividades:** adaptar textos permitidos; gravar metadata de origem; validar descoberta das 3 skills; handoff só pelo menu `/` se `disable-model-invocation` estiver ativo.
- **Aceite:** 3/3 no catálogo; tarefa moderada grava `TAREFA_ATUAL.md`; gate recusa “concluído” sem comando/exit/saída quando a verificação for obrigatória; handoff aponta e não recopiar o plano; typo não exige as três skills.
- **Testes:** descoberta; acionamento de planning em tarefa de vários passos; não acionamento em typo; gate com verificação não executada; invocação manual do handoff.
- **Integração:** núcleo + `AGENTS.md` + templates.
- **Riscos:** gate em pergunta teórica; handoff automático; plano longo.
- **Alternativa:** se o gatilho automático falhar, leitura nominativa.
- **Entregáveis:** três skills; evidência de descoberta; dogfooding autorizado a partir daqui.
- **Bloqueio:** Fase 1 incompleta; licença indefinida com tentativa de cópia literal.
- **Aprovação humana:** sim.

### Fase 3 — Planejamento e arquitetura

- **Objetivo:** decisões de desenho, dados e contrato.
- **Escopo:** `architecture`, `database-design`, `api-design`.
- **Externos:** matriz 4.2.
- **Dependências:** Fase 2.
- **Arquivos previstos:** as três skills e referências seletivas já existentes nos originais, depois de adaptar caminhos.
- **Aceite:** alternativa real produz trade-off; schema não defaulta Postgres; API descreve contrato sem exploração ofensiva; typo não carrega as três.
- **Testes:** descoberta; tarefa de schema; tarefa de endpoint; tarefa irrelevante.
- **Riscos:** ADR por detalhe local; carregar as três por associação.
- **Alternativa:** o principal lê a skill pelo nome se o gatilho falhar.
- **Aprovação humana:** sim.

### Fase 4 — Qualidade de código e testes

- **Objetivo:** review, causa raiz e desenho de testes.
- **Escopo:** `code-review`, `systematic-debugging`, `test-design`.
- **Externos:** matriz 4.2.
- **Dependências:** Fase 2; Fase 3 se a tarefa misturar contrato.
- **Aceite:** review cita `file:line` e cenário; debugging reproduz antes de corrigir; teste novo observa aceitação; TDD não dispara em typo.
- **Testes:** diff pequeno; bug reproduzível; comportamento novo.
- **Riscos:** review cosmética; TDD always-on.
- **Aprovação humana:** sim.

### Fase 5 — Segurança

- **Objetivo:** implementação segura, threat model curto, review defensiva e segurança de agente.
- **Escopo:** `secure-coding`, `security-review`, `threat-modeling`, `agent-security`.
- **Externos:** matriz 4.2, com bloqueios owasp e Apache-2.0.
- **Dependências:** Fase 4 recomendada; Fase 2 obrigatória.
- **Aceite:** superfície sensível aplica controle; review não traz payload; threat model cabe na tarefa; skill de agente não dispara em endpoint comum; tarefa só de autorização aplica segurança mesmo se o gatilho falhar.
- **Testes:** authz; upload se houver fixture; diff sem superfície; criação de tool fictícia em laboratório, sem alterar o laboratório atual da 0.4.3 — usar projeto controlado novo ou fixture descartável autorizada.
- **Riscos:** E16; copiar owasp; recomendação insegura residual.
- **Alternativa:** leitura nominativa das skills de segurança.
- **Aprovação humana:** sim.

### Fase 6 — Frontend e acessibilidade

- **Objetivo:** UI proporcional e piso de a11y.
- **Escopo:** `frontend-design`, `accessibility`.
- **Externos:** matriz 4.2; CC-BY fora.
- **Dependências:** Fase 2.
- **Aceite:** lê o existente; estados de UI; componente interativo cobre teclado e nome; screenshot não fecha qualidade; backend puro não carrega as duas.
- **Testes:** mudança visual; formulário; tarefa só de API. Preservar critérios comparativos da auditoria 0.3.6: continuidade, propósito, estados, a11y, sem estética imposta.
- **Riscos:** redesenho; WCAG 2.1 residual.
- **Aprovação humana:** sim.

### Fase 7 — Performance e observabilidade

- **Objetivo:** evidência de gargalo e sinais proporcionais.
- **Escopo:** `performance-engineering`, `observability`.
- **Externos:** matriz 4.2; k6 e observability-engineer sem cópia literal até licença.
- **Dependências:** Fase 2; `database-design`/`api-design` só se a tarefa as tocar.
- **Aceite:** palpite ≠ medição; k6 não é instalado; log sem segredo; script local não dispara APM.
- **Testes:** relato de lentidão; pedido de log; tarefa irrelevante.
- **Aprovação humana:** sim.

### Fase 8 — Subagents condicionais

- **Objetivo:** quatro contratos de delegação, sem uso padrão.
- **Escopo:** os quatro agents.
- **Externos:** architect-reviewer e test-runner adaptados; code-reviewer consolidado; security-reviewer criado.
- **Dependências:** skills `architecture`, `code-review`, `security-review`, `quality-gate`.
- **Arquivos previstos:** `.cursor/agents/*.md`; `templates/delegacao.md` já da Fase 1.
- **Aceite:** arquivos descobertos; descriptions curtas; `AGENTS.md` proíbe spawn padrão; fallback documentado; nenhum spawn em typo.
- **Testes:** descoberta; tarefa simples sem delegação; se o humano autorizar um spawn pontual, conferir diff e retorno. Não reabrir E5–E10 como bateria.
- **Riscos:** tratar arquivo como isolamento; paralelismo.
- **Alternativa:** principal + skill, já vigente.
- **Bloqueio:** confirmação humana do fallback ainda pendente — a fase pode preparar arquivos, mas não pode declarar uso padrão.
- **Aprovação humana:** sim.

### Fase 9 — Integração, distribuição e validação final

- **Objetivo:** catálogo de 17, payload, consumidor controlado, A/B proporcional.
- **Escopo:** integração; notices completos; cópia manual para projeto controlado; preservação de arquivos locais; comparação com e sem Cursor Code.
- **Dependências:** Fases 1–8 aceitas; decisão de licença se houver publicação; desenvolvimento local autoral não fica bloqueado só pela licença.
- **Aceite:** 17 skills descobertas; payload não inclui auditorias; consumidor preserva `## Projeto`, rules, docs e tarefa; A/B registra só o que for observável; Leozera 2.0 e Guildo **não** são modificados nesta V1 inicial, só considerados depois.
- **Testes:** estrutural do payload; distribuição de ensaio; regressão do núcleo; A/B em tarefas equivalentes.
- **Riscos:** copiar por cima do consumidor; declarar eficácia sem A/B.
- **Aprovação humana:** sim, inclusive para qualquer cópia a consumidor real.

---

## 10. Estratégia de validação

Não repetir a bateria E1–E18. Revalidar capacidade já observada só se o componente definitivo mudar o mecanismo.

### 10.1 Estrutural — automatizar

Diretórios; frontmatter; nomes; referências existentes; arquivos obrigatórios; consistência README/CHANGELOG/inventário; notices versus componentes adaptados; integridade do payload (sem `docs/validacao/`, sem `.env`).

### 10.2 Comportamental — proporcional ao risco

Descoberta; acionamento pertinente; acionamento indevido; recuperação por `TAREFA_ATUAL.md`; respeito ao escopo; aprovação humana em ação grave; quality gate; subagent só se autorizado.

E16 obriga revalidar seletividade nas skills definitivas, sem presumir que description resolve.

### 10.3 Integração

Funcionamento conjunto do núcleo; regressão após cada fase; compatibilidade com a IDE 3.35.19 no ambiente já usado; distribuição para projeto controlado; preservação de arquivos locais.

### 10.4 Comparativa A/B

Mesmo modelo, tarefa, stack e condições, com e sem Cursor Code. Medir só o observável: qualidade, correções, tools, leituras, delegações, tempo se a ferramenta já mostrar, tokens se a ferramenta já mostrar, aderência aos requisitos. Não inventar métrica. Frontend: critérios da auditoria 0.3.6.

### 10.5 Quality gate da implementação

Verificação obrigatória não executada impede aprovação da fase. Evidência: comando, código de saída, resultado observável. P0 e P1 bloqueiam, sujeito à confirmação humana de P1. P2 corrige ou justifica. P3 não bloqueia sozinho. Não alterar teste para obter verde. Política textual ≠ enforcement.

---

## 11. Dogfooding

Depois da Fase 2 aceita:

- `task-planning` planeja as fases seguintes;
- `quality-gate` valida entregas com evidência;
- `session-handoff` registra pausa real.

Depois da Fase 4: `code-review` e `test-design` entram nas implementações seguintes, quando o risco pedir.

Regras:

- componente não aprovado não é a única garantia da própria implementação;
- verificações determinísticas e critérios deste roadmap permanecem;
- regressão do núcleo: fallback para o procedimento da fase anterior e para o validador estrutural;
- dogfooding não autoriza spawn de subagent;
- recuperar `TAREFA_ATUAL.md` não autoriza ação grave.

---

## 12. Licenciamento e distribuição

Licença própria: pendente. MIT é candidata, não adotada.

Desenvolvimento autoral local **não** espera essa decisão. Publicação, `LICENSE` e distribuição ampla esperam.

`THIRD_PARTY_NOTICES.md` distingue autoral, adotado, adaptado e consolidado. Cada skill registra origem no `metadata`.

Pendências que bloqueiam cópia literal:

1. `owasp-security` sem `LICENSE` na pasta.
2. `k6-load-testing` sem `license`.
3. `observability-engineer` sem `license` no frontmatter.
4. Apache-2.0 de `frontend-design` sem copyright preenchido — reutilizar texto só com `LICENSE.txt` preservado.
5. CC-BY de `ui-ux-designer` — não reutilizar texto.
6. Superpowers: preservar MIT e crédito de Jesse Vincent se houver trecho.

Distribuição V1: cópia manual. Sem instalador, symlink ou submodule. Consumidor inicial: projeto controlado. Leozera 2.0 e Guildo ficam para depois, sem alteração agora. O framework permanece independente de FastAPI, Next.js e PostgreSQL.

---

## 13. Versionamento e Git

Não executar commit ou push nesta fase.

Estado atual: o commit `41d7932` existe; a documentação posterior a ele ainda não foi versionada (`README.md`, `CHANGELOG.md`, arquitetura, consolidação, `docs/validacao/`). Este roadmap também ficará fora desse commit até autorização.

Checkpoints propostos, todos sujeitos a pedido humano:

| ID | Quando | Conteúdo |
|---|---|---|
| G0 | antes da Fase 1 | checkpoint documental: fases 0.4.3.x, 0.4.3.6, 0.4.4 |
| G1 | aceite da Fase 1 | fundação |
| G2–G8 | aceite de cada fase 2–8 | unidade coerente |
| G9 | aceite da Fase 9 | candidata a `0.y.z` de pré-release, ainda não `1.0.0` |

Commits por unidade coerente. SemVer `0.y.z` até implementação e validação. `1.0.0` só depois disso. CHANGELOG em cada checkpoint. Rollback: `git revert` do checkpoint da fase, sem reescrever histórico publicado. Consumidor: não atualizar por cima; copiar de novo o payload e preservar arquivos locais.

Release: inventário completo; validação estrutural verde; validação comportamental proporcional registrada; notices; versão; aprovação humana; licença decidida se houver publicação.

---

## 14. Riscos e alternativas

| Risco | Alternativa |
|---|---|
| Reescrever o que poderia ser adaptado | seguir a matriz; preservar texto útil licenciado |
| Copiar licença indefinida | reescrever; bloquear literal |
| Confiar em description após E16 | leitura nominativa; verificação crítica no `AGENTS.md` |
| Spawnar subagent como isolado | fallback principal + skill |
| Gate tratado como barreira técnica | evidência de comando; aceite humano |
| Dogfooding circular | critério externo + validador |
| Payload apagar consumidor | cópia seletiva; seção `## Projeto` |
| Inflar `AGENTS.md` | recusar checklist de domínio |
| A/B sem equivalência | mesma tarefa, modelo e stack |
| Fase 1 começar sem checkpoint documental | G0 recomendado; ausência de commit não impede redação local, mas aumenta risco de perda |

---

## 15. Decisões humanas

Recomendações do avaliador **não** eram autorização humana. Em 24 de dezembro de 2026, o responsável humano registrou:

1. Licença própria: **adiada**. MIT permanece candidata. Não criar `LICENSE`.
2. Fallback dos subagents: **confirmado**. O agente principal aplica a skill pertinente até nova validação de isolamento.
3. P0 e P1: **bloqueiam** a entrega. P1 bloqueia mesmo sem exercício direto no E14.
4. Inventário 17 skills + 4 subagents: **confirmado**.
5. Experimento complementar C3: **adiado**. Não executar agora.
6. Este roadmap: **aprovado**. Fase 1: **autorizada** após o checkpoint G0.
7. Checkpoint documental G0: **autorizado**. Sem push.

C3 e C4 permanecem não executados. A Fase 2 não foi autorizada.

---

## 16. Critérios de release e definição de pronto da V1

A V1 está pronta somente se:

1. As 17 skills e os 4 subagents existirem no layout aprovado.
2. `AGENTS.md`, templates, notices e versão existirem.
3. A matriz de reaproveitamento tiver sido cumprida, com origem rastreável.
4. Nenhuma cópia literal tiver origem ou licença indefinida.
5. Validação estrutural automatizada passar.
6. Descoberta das 17 skills definitivas tiver sido observada.
7. Seletividade tiver sido revalidada de forma proporcional, sem declarar o E16 resolvido por description.
8. Quality gate definitivo tiver sido exercitado com evidência de comando, exit e saída.
9. Subagents permanecerem condicionais, com fallback confirmado.
10. Distribuição de ensaio em projeto controlado preservar arquivos locais.
11. Comparação A/B proporcional tiver sido registrada, sem métrica inventada.
12. README e CHANGELOG descreverem o estado real.
13. Aprovação humana da release.
14. Licença publicada, se o repositório for publicado.

A V1 **não** exige isolamento de subagent, paralelismo, compactação nativa, instalador nem adoção em Leozera 2.0 ou Guildo.

---

## 17. Critérios de aceite desta Fase 0.4.4

| # | Critério | Estado |
|---|---|---|
| 1 | Roadmap criado | este arquivo |
| 2 | Matriz dos 21 componentes | seção 4 |
| 3 | Dependências | seção 5 |
| 4 | Fases com contrato completo | seção 9 |
| 5 | Validação, dogfooding, riscos, pendências, checkpoints, pronto da V1 | seções 10–16 |
| 6 | Nenhum componente definitivo criado | atendido |
| 7 | Fase 1 não iniciada | atendido na redação original; a Fase 1 foi autorizada depois, para iniciar após o G0 |

---

## Encerramento

Roadmap de implementação da V1 aprovado. Matriz de reaproveitamento consolidada. Fase 0 encerrada. Checkpoint G0 autorizado. A Fase 1 inicia depois desse checkpoint. A Fase 2 não foi autorizada.
