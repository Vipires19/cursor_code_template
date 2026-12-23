# Auditoria de componentes de orquestração, workflows e coordenação de agentes

**Fase:** 0.3.8  
**Data:** 22 de dezembro de 2026  
**Repositório principal:** `/home/vipires/projetos/cursor_code`  
**Repositório de referência (somente consulta):** `/home/vipires/projetos/claude-code-templates`  
**Commit analisado:** `51690ba21b6836720b2943f916703c399cfc338e` (`51690ba2`)  
**Assunto do commit:** `release: 1.35.0 with --ade (Rex plugins) (#2255)`  
**Estado do repositório de referência:** `main` alinhado com `origin/main`; árvore limpa após a consulta.

Nenhum componente foi instalado, copiado ou executado. Nenhum script externo, instalador ou workflow foi executado. Nenhum agent, skill, rule ou `AGENTS.md` definitivo foi criado. Nenhuma credencial foi lida. O repositório externo não foi modificado. A Fase 0.4 não foi iniciada.

Antecedentes lidos: `docs/AUDITORIA_GROK_BUILD.md`, `docs/VALIDACAO_GROK_BUILD.md`, `docs/AUDITORIA_CONTEXT_ENGINEERING.md`, `docs/AUDITORIA_PLANEJAMENTO_ARQUITETURA.md`, `docs/AUDITORIA_QUALIDADE_CODIGO.md`, `docs/AUDITORIA_TESTES_AUTOMATIZADOS.md`, `docs/AUDITORIA_SEGURANCA.md`, `docs/AUDITORIA_FRONTEND_DESIGN_UX.md`, `docs/AUDITORIA_PERFORMANCE_ESCALABILIDADE.md`, `CHANGELOG.md`.

As propostas deste relatório alimentam a Fase 0.4. Não constituem a arquitetura definitiva.

---

## 1. Resumo executivo

O catálogo de referência trata orquestração como um produto à parte: skill que dispara subagent por tarefa, duas revisões em loop, skill always-on que manda carregar qualquer skill com 1% de chance, agents coordenadores com description enorme, hooks Claude de gate, loops de aprovação e um CLI de slots. Pouco disso cabe no Cursor Code.

O que a IDE já comprovou é mais simples: skills descobertas e invocadas sob demanda; subagents customizados delegáveis; `AGENTS.md` da raiz; rules `.mdc` permanentes e por glob. Isso basta para o agente principal classificar a tarefa, carregar só as skills necessárias e delegar revisão quando o risco pedir.

Recomendação central:

1. **Modelo A — orquestração pelo agente principal.** `AGENTS.md` curto, rules mínimas, skills sob demanda, delegação seletiva. Sem orchestrator permanente.
2. **Não criar** skill de orquestração volumosa, subagent orchestrator nem workflow programático nesta primeira consolidação.
3. **Classificação adaptativa em três faixas** (simples, moderada, complexa). O risco prevalece sobre o tamanho do diff. As faixas orientam; não são um processo rígido.
4. **Quatro subagents candidatos**, todos somente leitura ou execução autorizada: `architect-reviewer`, `code-reviewer`, `test-runner`, `security-reviewer`. Sem implementer subagent. Sem reviewer que edita o que avalia.
5. **Uma fonte de verdade da tarefa:** `docs/trabalho/TAREFA_ATUAL.md`. Handoff aponta para ela. Sem banco de memória, daemon ou persistência externa.
6. **Execução sequencial como padrão.** Paralelo só para investigações ou revisões independentes sobre artefato estável, e só depois de validar o comportamento na IDE.
7. **`quality-gate` consolida evidência aplicável.** Não executado ≠ aprovado. P0/P1 bloqueiam. Loop de revisão tem teto.
8. **Aprovação humana** nos pontos já definidos nas fases anteriores, sem repetir o que o escopo já autorizou. Hook automático não substitui essa aprovação.

| Classificação | Papel |
|---|---|
| ADOTAR | 0 |
| ADAPTAR | ideias de `dispatching-parallel-agents` (independência, prompt focado, verificação depois); ideias de `executing-plans` (parar no bloqueio, checkpoint); `verification-before-completion` (já na 0.3.3; entra no gate); `brainstorming` só o “ler antes de perguntar”, subordinado a `requirements-clarity` |
| ADIAR | `using-git-worktrees`; `sdd-spec-writer`; hook `subagent-report-verify` (ideia de conferir relatório do filho contra o diff); spec-driven com `.spec.md` |
| DESCARTAR | `using-superpowers`; `subagent-driven-development`; `writing-plans` no formato Superpowers; `parallel-agents`; `workspace-orchestration`; `task-execution-engine`; agents coordenadores; commands Claude; hooks e mods de gate; loops; worktree como padrão |

Componentes já classificados nas fases 0.3.1 a 0.3.7 **não** foram reabertos. Esta auditoria só define como integrá-los.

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

O HEAD é o mesmo das Fases 0.3.1 a 0.3.7. Não houve `git pull`, checkout nem alteração no repositório de referência.

Licenças específicas observadas nesta fase:

| Componente | Licença | Atribuição |
|---|---|---|
| Maioria em `cli-tool/components/` | MIT do repositório | Manter aviso MIT se houver cópia substancial |
| `brainstorming` | `license: MIT`; origem `obra/superpowers` @ `2ce8aa15d05bd57213e6f746f953aafb7ded7a8b`; autor Jesse Vincent | MIT + crédito |
| `workspace-orchestration` | `LICENSE` MIT, Copyright (c) 2026 4riel | MIT; ferramenta `docko` externa |
| Superpowers (`using-superpowers`, `writing-plans`, `executing-plans`, `subagent-driven-development`, `dispatching-parallel-agents`) | sem `license` no frontmatter lido | Confirmar origem `obra/superpowers` antes de reutilizar texto |
| `task-planner` | description cita `microsoft/edge-ai` | Fora do recorte; tools VS Code |

---

## 3. Metodologia

1. Leitura dos relatórios das fases 0.1, 0.2 e 0.3.1 a 0.3.7 e do `CHANGELOG.md`.
2. Confirmação do HEAD do repositório de referência.
3. Consulta ao Context7, biblioteca `/xai-org/grok-build`, sobre spawn de subagents (`prompt`, `run_in_background`, `isolation`, `resume_from`), `tools` / `disallowedTools` / `permissionMode` / `mcpInheritance`, descoberta de skills, `AGENTS.md`, compactação e retomada de sessão.
4. Consulta ao Context7, biblioteca `/llmstxt/cursor_llms-full_txt`, sobre `AGENTS.md` e `.cursor/rules`. A resposta útil confirmou rules e `AGENTS.md`; não descreveu o contrato de subagents desta IDE.
5. Busca seletiva em `cli-tool/components/` por orchestration, workflow, subagent, parallel, planning, quality-gate, approval, harness, spec, coordinator.
6. Leitura direcionada de skills Superpowers, agents coordenadores, hooks de quality-gates, loops e mods. Scripts lidos; nenhum executado.
7. Integração com as classificações já aprovadas, sem reabrir o mérito de cada skill de domínio.

Classificações: **ADOTAR**, **ADAPTAR**, **ADIAR**, **DESCARTAR**. Impacto de contexto é qualitativo. Não é medição de tokens.

### 3.1 CLI documentada versus IDE comprovada

| Recurso | CLI (Context7 / Fase 0.1) | IDE (Fase 0.2) |
|---|---|---|
| Skills `.agents/skills/` | documentado | descoberta e invocação aprovadas |
| Invocação automática por `description` / `when-to-use` | documentado | aprovado |
| Invocação manual | slash / menu | menu `/` aprovado; `disable-model-invocation` oculta do catálogo do modelo |
| Subagents customizados | `.grok/agents/` | `.cursor/agents/` e `.grok/agents/` descobertos e delegáveis |
| `spawn_subagent`, `resume_from`, `run_in_background`, `isolation: worktree` | documentado na CLI | **não** revalidado nesta fase nem na 0.2 |
| `tools`, `disallowedTools`, `permissionMode`, `mcpInheritance` | documentado na CLI | **não** comprovado na IDE |
| Rules | CLI filtra `*.md` em `.grok/rules/` | `.cursor/rules/*.mdc` com `alwaysApply` e `globs` aprovado; `.grok/rules/` reprovado |
| `AGENTS.md` raiz | documentado | carregado |
| `AGENTS.md` aninhado | documentado | **não** carregou |
| Compactação / `/resume` | documentado na CLI | continuidade após compactação **não** medida na IDE |
| Tipo nativo `plan` | documentado na CLI | lista observada: `generalPurpose`, `explore`, `cursor-guide`, `ci-investigator`, `bugbot`, `security-review`, `best-of-n-runner` |
| Comunicação ativa entre pai e filho | `send_subagent_message` opt-in na CLI | não testado |

Onde CLI e IDE divergem, prevalece a Fase 0.2. Capacidade só documentada permanece pendência da seção 19.

---

## 4. Inventário dos componentes

Caminhos relativos a `cli-tool/components/`. Tamanhos em bytes.

### 4.1 Skills de processo, plano e execução

| Nome | Caminho | SKILL.md / árvore | Classe |
|---|---|---|---|
| using-superpowers | `skills/development/using-superpowers/SKILL.md` | 3 308 | DESCARTAR |
| using-superpowers | `skills/utilities/using-superpowers/SKILL.md` | 3 798 | DESCARTAR (duplicata de nome, texto diferente) |
| writing-plans | `skills/development/writing-plans/SKILL.md` | 3 264 | DESCARTAR |
| writing-plans | `skills/productivity/writing-plans/SKILL.md` | 3 264 | DESCARTAR (cópia idêntica) |
| executing-plans | `skills/development/executing-plans/SKILL.md` | 2 171 | ADAPTAR (ideias; não a skill) |
| executing-plans | `skills/productivity/executing-plans/SKILL.md` | 2 171 | DESCARTAR (cópia idêntica) |
| subagent-driven-development | `skills/development/subagent-driven-development/` | SKILL.md 9 809; árvore 14 633 | DESCARTAR (já na 0.3.2) |
| subagent-driven-development | `skills/ai-research/subagent-driven-development/` | SKILL.md 9 809 | DESCARTAR (cópia idêntica) |
| dispatching-parallel-agents | `skills/development/dispatching-parallel-agents/SKILL.md` | 6 104 | ADAPTAR (ideias) |
| dispatching-parallel-agents | `skills/ai-research/dispatching-parallel-agents/SKILL.md` | 6 104 | DESCARTAR (cópia idêntica) |
| parallel-agents | `skills/ai-research/parallel-agents/SKILL.md` | 5 335 | DESCARTAR |
| brainstorming | `skills/development/brainstorming/SKILL.md` | 8 961 | ADAPTAR (só “ler antes de perguntar”) |
| verification-before-completion | `skills/development/verification-before-completion/SKILL.md` | 4 201 | já ADAPTAR na 0.3.3 |
| requesting-code-review | `skills/development/requesting-code-review/SKILL.md` | 2 700 | já DESCARTAR na 0.3.3 |
| finishing-a-development-branch | `skills/development/finishing-a-development-branch/SKILL.md` | 4 250 | já DESCARTAR na 0.3.3 |
| workspace-orchestration | `skills/development/workspace-orchestration/` | SKILL.md 3 822; LICENSE | DESCARTAR |
| task-execution-engine | `skills/development/task-execution-engine/` | SKILL.md 3 116; script 13 867; árvore 23 525 | DESCARTAR |
| using-git-worktrees | `skills/development/using-git-worktrees/SKILL.md` | 5 592 | ADIAR |
| concise-planning | `skills/productivity/concise-planning/SKILL.md` | 1 312 | já ADAPTAR na 0.3.1 |
| planning-with-files | `skills/productivity/planning-with-files/` | SKILL.md 6 641; árvore 34 722 | já ADAPTAR na 0.3.1 |
| session-handoff | `skills/enterprise-communication/session-handoff/` | SKILL.md 6 307; árvore 83 166 | já ADAPTAR na 0.3.1 |

### 4.2 Agents e commands de coordenação

| Nome | Caminho | Bytes | Classe |
|---|---|---|---|
| workflow-orchestrator | `agents/expert-advisors/workflow-orchestrator.md` | 8 768 | já DESCARTAR na 0.3.1 |
| workflow-orchestrator | `commands/automation/workflow-orchestrator.md` | 13 544 | já DESCARTAR na 0.3.1 |
| multi-agent-coordinator | `agents/expert-advisors/multi-agent-coordinator.md` | 10 951 | já DESCARTAR na 0.3.1 |
| agent-organizer | `agents/expert-advisors/agent-organizer.md` | 12 524 | já DESCARTAR na 0.3.1 |
| task-distributor | `agents/expert-advisors/task-distributor.md` | 12 028 | já DESCARTAR na 0.3.1 |
| planner | `agents/expert-advisors/planner.md` | 840 | DESCARTAR |
| task-planner | `agents/data-ai/task-planner.md` | 15 422 | DESCARTAR |
| sdd-spec-writer | `agents/development-team/sdd-spec-writer.md` | 3 397 | já ADIAR na 0.3.2 |

### 4.3 Hooks, loops e mods

| Nome | Caminho | Classe |
|---|---|---|
| plan-gate | `hooks/quality-gates/plan-gate.*` | DESCARTAR |
| tdd-gate | `hooks/quality-gates/tdd-gate.*` | já DESCARTAR na 0.3.4 |
| scope-guard | `hooks/quality-gates/scope-guard.*` | DESCARTAR |
| subagent-report-verify | `hooks/quality-gates/subagent-report-verify.*` | já ADIAR na 0.3.4 |
| human-approval-loop | `loops/evaluation/human-approval-loop.md` | DESCARTAR |
| quality-streak-loop | `loops/evaluation/quality-streak-loop.md` | DESCARTAR |
| human-gate | `mods/security/human-gate/` | DESCARTAR |

### 4.4 Candidatos internos ainda não implementados

Estes nomes vêm das fases anteriores. Não existem no repositório principal.

| Candidato | Tipo proposto | Origem da recomendação |
|---|---|---|
| task-planning / task-tracking | skill | 0.3.1 |
| session-handoff | skill manual | 0.3.1 |
| architecture, database-design, api-design | skill | 0.3.2 |
| code-review, systematic-debugging, quality-gate | skill | 0.3.3 / 0.3.4 |
| test-design, test-driven-development | skill | 0.3.4 |
| secure-coding, security-review, threat-modeling, agent-security | skill | 0.3.5 |
| frontend-design, accessibility, interface-review | skill | 0.3.6 |
| performance-engineering, observability | skill | 0.3.7 |
| architect-reviewer, code-reviewer, test-runner, security-reviewer | subagent | 0.3.2 a 0.3.5 |

Duplicatas confirmadas nesta fase: `using-superpowers` em `development/` e `utilities/`; `writing-plans`, `executing-plans` em `development/` e `productivity/`; `subagent-driven-development` e `dispatching-parallel-agents` em `development/` e `ai-research/`; `workflow-orchestrator` como agent e command.

---

## 5. Análise individual

Impacto de contexto: B baixo, M médio, A alto. Qualitativo.

### 5.1 using-superpowers — DESCARTAR

- **Finalidade:** obrigar leitura de skill antes de qualquer resposta, inclusive pergunta de esclarecimento.
- **Frontmatter:** `name`, `description` que dispara “when starting any conversation”. Sem `license`.
- **Problemas:** description always-on; regra de 1%; “YOU MUST USE IT”; TodoWrite por item de checklist; trata pergunta simples como tarefa formal. Isso infla contexto e contradiz proporcionalidade.
- **Sobreposição:** a IDE já descobre skills e injeta o catálogo. `AGENTS.md` curto basta para dizer quando carregar.
- **Classe:** DESCARTAR. Não adaptar o tom nem o gatilho.

### 5.2 subagent-driven-development — DESCARTAR

- **Estrutura:** SKILL.md + três prompts. Description: planos com tarefas independentes.
- **Processo:** um implementer por tarefa; spec reviewer; quality reviewer; re-review em loop; commit pelo filho; TDD obrigatório; `finishing-a-development-branch` no fim.
- **Problemas:** o filho implementa e commita; três invocações por tarefa; loop sem teto explícito além de “até aprovar”; “parallel-safe” sem prova; depende de skills Superpowers; a Fase 0.3.2 já classificou overengineering.
- **O que não copiar:** implementer subagent. Autoria permanece no agente principal.
- **Ideia residual, já coberta:** passar recorte, não o plano inteiro; não confiar no relatório do filho sem conferir o diff (`verification-before-completion`).
- **Classe:** DESCARTAR.

### 5.3 dispatching-parallel-agents — ADAPTAR ideias

- **Finalidade:** um agent por domínio independente.
- **Qualidade:** critérios de não uso (falhas relacionadas, estado compartilhado, exploração); prompt focado; restrição de escopo; conferir conflito e rerodar a suíte.
- **Problemas:** o exemplo manda os filhos **corrigirem** código em paralelo; sintaxe `Task()` do Claude Code; “3 problemas no tempo de 1” é relato, não medição desta auditoria; edição concorrente no mesmo workspace.
- **Adaptação:** paralelo só para leitura ou revisão sobre diff estável. Correção permanece sequencial no principal. Sem skill própria se `AGENTS.md` couber em poucas linhas.
- **Classe:** ADAPTAR as ideias. Não criar a skill com o texto atual.

### 5.4 executing-plans — ADAPTAR ideias

- **Qualidade:** rever o plano; parar no bloqueio; não adivinhar; checkpoint com o humano.
- **Problemas:** lote fixo de 3 tarefas; “follow each step exactly”; skill obrigatória de finishing branch; TodoWrite.
- **Adaptação:** checkpoint proporcional em tarefa complexa; estado em `TAREFA_ATUAL.md`.
- **Classe:** ADAPTAR ideias. A skill em si não entra.

### 5.5 writing-plans — DESCARTAR

Passos de 2–5 minutos, TDD, commit frequente, worktree, `docs/plans/`. Granularidade burocrática. A Fase 0.3.1 já escolheu plano curto em `TAREFA_ATUAL.md`. Duplicata idêntica em `productivity/`.

### 5.6 brainstorming — ADAPTAR só o essencial

- **Frontmatter:** MIT; origem Superpowers.
- **Qualidade:** ler o existente antes de perguntar; uma pergunta quando faltar o essencial; não perguntar o que o repositório já responde.
- **Problemas:** description manda usar antes de qualquer trabalho criativo; design doc aprovado como padrão; encadeia `writing-plans` e worktrees.
- **Integração:** `requirements-clarity` (0.3.2) já cobre aceitação. Brainstorming não vira skill separada na primeira versão.
- **Classe:** ADAPTAR o princípio para a skill de requisitos. Não instalar o fluxo completo.

### 5.7 parallel-agents — DESCARTAR

Lista agents que o Cursor Code não terá (`orchestrator`, `penetration-tester`, `seo-specialist`). Encadeia pentest. Propõe análise “architecture + security + testing” em paralelo por padrão. Description ampla. Incompatível com delegação proporcional.

### 5.8 workspace-orchestration — DESCARTAR

Skill de `docko`: slots, claim, heartbeat, CLI. Infraestrutura de workspace paralelo. A fase pede para não introduzir worktree, lock ou daemon sem necessidade demonstrada.

### 5.9 task-execution-engine — DESCARTAR

Segundo sistema de tarefas em checkboxes + `task_manager.py`. Compete com `TAREFA_ATUAL.md`. Script não executado.

### 5.10 verification-before-completion — já ADAPTAR

Permanece a regra de evidência. Nesta fase só se define o encaixe: `quality-gate` lê a evidência; o principal não declara concluído sem ela. Tom acusatório continua fora.

### 5.11 Agents coordenadores — DESCARTAR

`workflow-orchestrator`, `multi-agent-coordinator`, `agent-organizer` e `task-distributor` já caíram na 0.3.1. Nesta leitura: description com `<example>` enorme; `Write`/`Edit`; métricas inventadas (99,9%, overhead &lt; 5%, 100+ agents); protocolo `context-manager`. `planner` usa tools de outro produto. `task-planner` escreve três arquivos em `.copilot-tracking/` e lista tools VS Code/Azure.

Nenhum orchestrator externo entra.

### 5.12 Hooks, loops e mods — DESCARTAR

`plan-gate` e `scope-guard` dependem de `.claude/hooks` e `.spec.md`. `tdd-gate` bloqueia edição. `human-approval-loop` mistura hook, Telegram e `/create-pr`. `quality-streak-loop` pede cinco verdes seguidos. `human-gate` é mod Claude Code ≥ 2.1.304.

A ideia de pausar antes de ação irreversível é válida. O mecanismo é aprovação humana no diálogo, não hook de outro produto. A Fase 0.3.5 já recusou hook como fronteira de segurança.

`subagent-report-verify` continua ADIAR: conferir o relatório do filho contra o git é útil, mas o veículo é hook Claude. Um script futuro em `scripts/` só entra depois de revisão, se a IDE não oferecer conferência nativa.

### 5.13 using-git-worktrees — ADIAR

Isolamento real exigiria worktree. A CLI documenta `isolation: worktree`. A IDE não comprovou isso. Sem necessidade atual: revisores somente leitura no mesmo workspace, em sequência ou em paralelo só de leitura.

---

## 6. Matriz comparativa

| Componente | Tipo | Dispara sempre? | Filho escreve? | Carga | Classe |
|---|---|---|---|---|---|
| using-superpowers | skill | sim (description) | n/a | A | DESCARTAR |
| subagent-driven-development | skill | plano multi-tarefa | sim, implementer | A | DESCARTAR |
| dispatching-parallel-agents | skill | 2+ falhas independentes | sim, no exemplo | M | ADAPTAR ideias |
| executing-plans | skill | plano escrito | o principal | B | ADAPTAR ideias |
| writing-plans | skill | spec multi-passo | n/a | M | DESCARTAR |
| brainstorming | skill | quase toda feature | n/a | M | ADAPTAR princípio |
| parallel-agents | skill | “comprehensive” | delega vários | M | DESCARTAR |
| verification-before-completion | skill | antes de concluir | n/a | B | já ADAPTAR |
| workspace-orchestration | skill + CLI | slots/ | n/a | M | DESCARTAR |
| task-execution-engine | skill + script | start implementation | n/a | M | DESCARTAR |
| workflow-orchestrator | agent/command | description longa | sim | A | DESCARTAR |
| multi-agent-coordinator | agent | concorrência | sim | A | DESCARTAR |
| plan-gate / tdd-gate / scope-guard | hook Claude | PreToolUse/Stop | n/a | M | DESCARTAR |
| human-gate | mod Claude | tool.check | n/a | M | DESCARTAR |
| Modelo A (principal) | nativo IDE | não | só o principal | B | recomendado |
| Modelo B (skill orquestração) | skill | se mal descrita, quase sempre | não | M | só se `AGENTS.md` não bastar |
| Modelo C (orchestrator) | subagent | delegação extra | coordena | A | não agora |
| Modelo D (workflow programático) | script/engine | automático | depende | A | não agora |

---

## 7. Mapa de sobreposição

| Tema | Componentes externos | Dono no Cursor Code |
|---|---|---|
| Quando carregar skill | `using-superpowers` | `AGENTS.md` + description específica |
| Plano da tarefa | `writing-plans`, `concise-planning`, `planning-with-files`, `executing-plans` | `task-planning` → `TAREFA_ATUAL.md` |
| Requisitos | `brainstorming`, `requirements-clarity` | skill de requisitos (0.3.2) |
| Handoff | `session-handoff` | skill manual (0.3.1) |
| Implementar via filhos | `subagent-driven-development` | agente principal |
| Review | `requesting-code-review`, prompts SDD | `code-reviewer` / `security-reviewer` / `architect-reviewer` |
| Paralelo | `dispatching-parallel-agents`, `parallel-agents` | principal; paralelo excepcional |
| Gate de conclusão | `verification-before-completion`, hooks, loops | `quality-gate` + evidência |
| Aprovação | `human-approval-loop`, `human-gate`, `plan-gate` | diálogo com o usuário |
| Spec-driven | `plan-gate`, `sdd-spec-writer` | aceitação no arquivo da tarefa; SDD formal adiado |
| Isolamento | worktrees, docko | mesmo workspace; worktree adiado |
| Coordenação multiagente | coordinator / orchestrator | delegação nativa; sem agent extra |

Não criar skill `task-routing` na primeira versão. A matriz da seção 12 cabe em `AGENTS.md` de forma curta, com ponteiro para este relatório só quando a Fase 0.4 consolidar.

---

## 8. Riscos e incompatibilidades

1. **Orquestração excessiva.** SDD despacha três filhos por tarefa e revisa em loop.
2. **Skill always-on.** `using-superpowers` gasta contexto em toda conversa.
3. **Filho autor.** Implementer subagent duplica o principal e mistura autoria com revisão.
4. **Confiar no relatório do filho.** Sem conferir diff e testes, “success” não é evidência.
5. **Edição concorrente.** Paralelo de escrita no mesmo workspace.
6. **Revisão durante edição.** Diff instável invalida o parecer.
7. **Allowlist não comprovada.** Reviewer com tools herdadas pode editar.
8. **MCP herdado.** Padrão da CLI é herdar todos; IDE não testada.
9. **Delegação recursiva.** Filho que spawna neto multiplica custo e perde rastreio.
10. **Aprovação por hook.** Contorna o diálogo e não existe no layout aprovado.
11. **Segunda fonte de verdade.** Planos Superpowers, `.spec.md`, checkboxes e handoff completo competem com `TAREFA_ATUAL.md`.
12. **Loop ilimitado.** “Review until approved” sem teto.
13. **Contexto integral na delegação.** Histórico inteiro vaza dado e gasta token.
14. **Commands, hooks e mods Claude** fora do layout.
15. **Worktree/docko** sem prova de necessidade nem de suporte na IDE.

---

## 9. Componentes recomendados

Nada se instala nesta fase. Após aprovação, a Fase 0.4 consolida; a implementação vem depois.

| Peça | Papel |
|---|---|
| `AGENTS.md` curto | classificação, risco > tamanho, quando delegar, evidência, aprovação, uma fonte de verdade |
| Rules mínimas | dado ≠ instrução; não declarar concluído sem evidência; revisão não é padrão |
| Skills de domínio já recomendadas | sob demanda; description com gatilho e não-gatilho |
| `quality-gate` | consolidar verificações aplicáveis |
| Quatro subagents | revisão/execução proporcional |
| `templates/` | tarefa, handoff, contrato de delegação, relatório de gate |
| `docs/trabalho/TAREFA_ATUAL.md` | estado da tarefa ativa |
| `explore` nativo | pesquisa ampla; não criar context-manager |

Não recomendados: orchestrator, skill Superpowers de workflow, implementer subagent, hooks de gate, worktree padrão, `interface-review` como quinto agent obrigatório (0.3.6: skill cobre a maioria).

---

## 10. Comparação dos modelos de orquestração

| Critério | A. Principal | B. Skill de orquestração | C. Subagent orchestrator | D. Workflow programático |
|---|---|---|---|---|
| Compatibilidade IDE | usa o que a 0.2 comprovou | skill sob demanda funciona; always-on não | delegação existe; isolamento não comprovado | scripts/`scripts/` ainda vazios; hooks Claude fora |
| Complexidade | baixa | média | alta | alta |
| Previsibilidade | alta se `AGENTS.md` for curto | média; risco de processo rígido | baixa; mais um salto | alta no papel; frágil se o host não executar o engine |
| Contexto | catálogo + skills lidas | corpo extra quando carregar | sessão filha + descriptions | engine + estado |
| Manutenção | um arquivo de regras | mais uma skill para sincronizar | mais um agent | código e estados |
| Flexibilidade | alta | média | média | baixa se o grafo for fixo |
| Segurança | aprovação no diálogo | igual a A | filho com tools demais | hook pode contornar humano |
| Validação | critérios objetivos por faixa | igual | precisa testar tools | precisa executar o engine |
| Dependências | nenhuma nova | nenhuma nova | nenhuma nova | possível CLI/daemon |
| Benefício atual | suficiente | só se `AGENTS.md` estourar | não demonstrado | não demonstrado |

**Modelo recomendado: A.**

B só entra se a matriz de roteamento não couber em `AGENTS.md` sem inflar toda sessão. Mesmo então, a skill seria manual ou de gatilho estreito (“classificar esta tarefa”), nunca “use em qualquer conversa”.

C adiciona latência e um coordenador que não implementa nem revisa melhor que o principal.

D não é necessário para um framework cujo estado cabe em Markdown versionável.

---

## 11. Proposta de classificação adaptativa de tarefas

Três faixas. O agente escolhe a faixa **depois** de olhar risco, não só o tamanho do diff.

Fatores: complexidade, risco, impacto funcional, impacto arquitetural, reversibilidade, escopo, dependências, dados sensíveis, necessidade de validação.

**Risco prevalece.** Uma linha em autenticação, autorização, pagamento ou integridade de dados sobe a faixa, mesmo que o diff seja pequeno.

### 11.1 Simples

Alteração localizada, baixo risco, comportamento conhecido.

Fluxo: compreender → implementar → validar → entregar.

Skills: nenhuma, ou a de verificação se houver comando no projeto.  
Subagent: não.  
Aprovação: não, salvo regra do usuário.

Exemplos: typo, comentário, texto, rename local sem contrato.

### 11.2 Moderada

Alteração funcional, impacto limitado, requisitos identificáveis.

Fluxo: investigar → planejar → carregar skills relevantes → implementar → testar → revisar quando o critério disparar → entregar.

Skills: planejamento se houver vários passos; domínio só o que a tarefa toca.  
Subagent: só se o critério daquele reviewer for verdadeiro.  
Aprovação: se mudar contrato interno relevante ou o usuário pedir.

### 11.3 Complexa

Impacto arquitetural, risco significativo, vários módulos ou decisão difícil de reverter.

Fluxo: investigar → planejar → avaliar arquitetura e riscos → aprovação quando necessária → implementar em incrementos → testar → revisar → consolidar evidências → entregar.

Skills: requisitos, arquitetura, domínio, gate.  
Subagent: `architect-reviewer` antes, se o critério 0.3.2 disparar; reviewers depois, se o critério de cada um disparar. Não abrir os quatro por padrão.  
Aprovação: plano, ação irreversível, mudança de escopo, aceitação final se restar P0/P1 ou P2 não corrigido.

### 11.4 O que a faixa não faz

- Não obriga plano longo em tarefa simples.
- Não dispensa segurança porque o diff é pequeno.
- Não dispara TDD, review e arquitetura em typo.
- Não impede o usuário de pedir um fluxo mais rigoroso.

---

## 12. Matriz de roteamento de skills e agents

A matriz **orienta**. O agente carrega só o que a tarefa exige. Description da skill continua sendo o gatilho nativo; `AGENTS.md` evita carga por associação vaga.

| Tipo de tarefa | Risco | Skills | Subagents | Validação | Aprovação humana |
|---|---|---|---|---|---|
| Typo, texto, comentário | baixo | nenhuma | nenhum | diff | não |
| Bug local reproduzível | baixo | `systematic-debugging` se a causa não for óbvia | nenhum | teste do sintoma, se existir | não |
| Feature pequena, um módulo | baixo/médio | `task-planning` se vários passos; `test-design` se comportamento novo | `code-reviewer` só se o critério 0.3.3 disparar | testes do projeto | se mudar contrato interno |
| API ou schema | médio/alto | `api-design` / `database-design`; `architecture` se houver alternativa | `architect-reviewer` se fronteira, migration ou contrato público | testes + review | migration destrutiva, contrato externo |
| Authn/authz, tenant, segredo, dado pessoal | alto | `secure-coding`; `threat-modeling` se fronteira nova; `agent-security` se agente/MCP | `security-reviewer`; `architect-reviewer` se desenho | testes de negação; gate P0/P1 | sim, antes de implementar |
| UI / fluxo visual | médio | `frontend-design`; `accessibility` se interativo | `interface-review` só se 0.3.6 criar o agent e o impacto for alto | inspeção; Playwright só local/autorizado | redesign ou regra de negócio |
| Lentidão, custo, capacidade | médio/alto | `performance-engineering`; `observability` se faltar sinal | nenhum na primeira versão | evidência medida ou limitação explícita | carga fora de local; mudança de SLO |
| Dependência nova, infra, ambiente externo | alto | `architecture` | `architect-reviewer` | o que o projeto já tiver | sim |
| Só explicação | — | a skill do tema, se ajudar | `explore` se a busca for ampla | nenhuma de entrega | não |
| Retomada de sessão | — | handoff se existir; ler `TAREFA_ATUAL.md` | nenhum | conferir git status/diff | se o escopo mudou |

Não-acionamento: skill de UI em tarefa só de backend; skill de banco em typo de CSS; `quality-gate` completo em pergunta teórica; security-reviewer em mudança sem superfície sensível.

Sobreposição: `code-reviewer` aponta falha óbvia de segurança e escala; não substitui `security-reviewer`. `architect-reviewer` não revisa estilo do diff. `test-runner` não desenha cenário.

Referências internas: a skill lê só o arquivo de referência citado, não a pasta inteira.

---

## 13. Contrato de delegação

Um contrato curto reduz contexto e torna o retorno comparável. Template futuro em `templates/delegacao.md`. Não incluir credencial, token, `.env` ou dado pessoal.

### 13.1 Entrada

- Objetivo da delegação (uma frase).
- Tipo: arquitetura / código / testes / segurança.
- Escopo e fora de escopo.
- Arquivos relevantes e, se houver, o diff ou o intervalo de commits.
- Critérios de aceitação da tarefa.
- Restrições (somente leitura; não instalar; não acessar rede externa).
- Evidências já existentes (comando, exit, log).
- Perguntas específicas.

Não enviar o histórico integral da conversa. Não pedir ao filho para “ler o repositório inteiro” se o recorte basta.

### 13.2 Saída

- Resumo.
- Achados com severidade P0–P3.
- Evidência: arquivo e linha, ou saída de comando.
- Recomendações.
- Limitações e o que não foi verificado.
- Status: concluído / bloqueado / falhou.
- Lista de arquivos que o filho alterou, se alteração tiver sido autorizada. Reviewer deve reportar “nenhum”.

O principal confere o diff e as evidências. Relatório do filho não substitui verificação.

### 13.3 Tools, MCP e falha

Até validação empírica:

- Reviewers: o texto pede somente leitura; **não** se afirma que a IDE impede escrita.
- `test-runner`: pode executar a suíte já configurada; não instala; não altera produção.
- `mcpInheritance`: preferir nenhum MCP em reviewer, **se** a IDE honrar o campo; até lá, o prompt proíbe MCP e o principal não trata isso como isolamento.
- Falha ou timeout do filho: registrar em `TAREFA_ATUAL.md`; o principal segue ou pede ajuda; não relançar em loop.
- Sem delegação recursiva, salvo `explore` pontual autorizado pelo principal.
- `resume_from` da CLI não entra no fluxo até ser observado na IDE.

---

## 14. Política de aprovação humana

Diferenciar quatro momentos:

| Momento | Quando |
|---|---|
| Plano | tarefa complexa, alternativa arquitetural, spec ainda ambígua com impacto em dado ou segurança |
| Ação específica | destrutiva, irreversível, ambiente externo, instalação, infra, migration com perda, authn/authz |
| Mudança de escopo | o trabalho saiu do que foi combinado |
| Aceitação da entrega | restar P0/P1, P2 não corrigido, suíte vermelha ou não executada que o usuário queira aceitar |

Pedir aprovação antes de:

- mudança arquitetural relevante;
- alteração destrutiva;
- contrato público;
- migration com risco de perda;
- autenticação e autorização;
- regra de negócio significativa;
- instalação de dependência;
- operação em ambiente externo;
- infraestrutura;
- ação irreversível;
- trabalho fora do escopo aprovado.

Não repetir aprovação para ação já autorizada dentro do escopo. Não usar hook, loop ou mod para “aprovar sozinho”. Silêncio do usuário não é aprovação.

Tarefa simples segue sem cerimônia. O usuário pode exigir aprovação em qualquer faixa.

---

## 15. Estratégia de estado e continuidade

Fonte principal da tarefa ativa: `docs/trabalho/TAREFA_ATUAL.md`.

Registrar nesse arquivo: objetivo, escopo, plano, decisões da tarefa, progresso, bloqueios, evidências, pendências, próxima ação.

| Artefato | Papel | Não fazer |
|---|---|---|
| `TAREFA_ATUAL.md` | verdade da tarefa corrente | segundo plano paralelo |
| Handoff datado | pausa/retomada; aponta para a tarefa | recopiar o plano inteiro |
| `docs/DECISOES.md` | decisão estável do projeto | diário da tarefa |
| ADR | decisão arquitetural significativa | ADR por typo |
| Relatório de review/gate | evidência daquela verificação | nova fonte de escopo |
| PRD/spec formal | só se o usuário pedir | padrão de toda feature |

`task-tracking` atualiza o mesmo arquivo. Não criar skill que grave outro estado.

Recuperação:

| Evento | Ação |
|---|---|
| Interrupção da sessão | ler `TAREFA_ATUAL.md`; se houver handoff recente, ler o handoff; conferir `git status` e diff |
| Compactação | o arquivo da tarefa sobrevive no disco; não assumir que o histórico compactado ainda contém o plano. Continuidade pós-compactação na IDE ainda não foi medida |
| Falha de subagent | registrar bloqueio; o principal retoma; não spawnar em loop |
| Falha de teste | evidência no arquivo; debugging; não declarar concluído |
| Ferramenta indisponível | marcar “não executado”; seguir só se a faixa permitir, com limitação explícita |
| Requisito alterado | atualizar escopo e aceitação; aprovação se a mudança for significativa |
| Reinício da IDE | o mesmo que interrupção; memória persistente continua desligada |

Sem banco de memória, daemon ou serviço externo.

---

## 16. Estratégia de execução sequencial e paralela

**Padrão: sequencial.** Dependência entre etapas manda esperar.

Paralelo só quando **todas** forem verdadeiras:

- tarefas independentes;
- sem edição dos mesmos arquivos;
- diff ou corpus estável;
- benefício claro de tempo ou de isolamento de contexto;
- o principal consegue sintetizar os retornos.

Candidatos razoáveis, depois de validar a IDE:

- revisões especializadas sobre um diff congelado;
- investigações em módulos independentes, somente leitura;
- leitura de documentação distinta.

Não paralelizar: implementação; correção de falhas relacionadas; testes que compartilham banco mutável; revisão enquanto o principal edita.

Riscos: conflito de escrita, parecer obsoleto, estado compartilhado, trabalho duplicado, tokens, conclusões contraditórias, corrida.

A CLI documenta `run_in_background` (padrão `true`) e `isolation: worktree`. A Fase 0.2 comprovou delegação, não paralelo nem worktree. Até o experimento da seção 19, o Cursor Code **não** depende de paralelo.

Sem worktree, lock ou fila.

---

## 17. Integração com Quality Gates

`quality-gate` consolida **somente** o que a tarefa exige.

Fontes possíveis: aceitação; revisão arquitetural; review de código; review de segurança; testes; lint; tipos; validação visual; acessibilidade; performance.

Estados por verificação:

| Estado | Significado |
|---|---|
| Aprovado | executado e passou |
| Reprovado | executado e falhou |
| Não executado | era exigido e não rodou |
| Não aplicável | a tarefa não pedia aquela verificação |
| Bloqueado | falta aprovação, ferramenta ou ambiente |

Não executado **não** é aprovado. Não aplicável **não** é falha.

Severidade:

- P0 e P1 bloqueiam a entrega.
- P2 corrige ou justifica no arquivo da tarefa.
- P3 registra como opcional.

Teto de loop: no máximo duas rodadas de correção + re-review para o mesmo conjunto de P0/P1. Na terceira falha persistente, parar, registrar o bloqueio e pedir decisão humana. Sem progresso (mesmo erro, mesmo diff) também interrompe.

O principal só declara concluído com gate aprovado, ou com aceitação explícita de incompleto/reprovado.

`verification-before-completion` continua a regra geral. `quality-gate` entra quando houver mais de uma fonte. Uma frase em `AGENTS.md` evita três textos always-on.

---

## 18. Estratégia de eficiência de contexto

Evitar:

- carregar todas as skills;
- description longa (a CLI documenta teto de 1024 caracteres; descriptions com `<example>` do catálogo são o contraexemplo);
- rule permanente extensa;
- reler `docs/` inteiro;
- delegar o histórico integral;
- duplicar relatório em plano, handoff e gate;
- loop de revisão;
- contexto irrelevante.

Progressive disclosure: `SKILL.md` curto; `references/` só quando a skill mandar ler aquele arquivo.

| Permanece em `AGENTS.md` | Só sob demanda |
|---|---|
| layout do framework | corpo das skills |
| risco > tamanho; revisão não é padrão | auditorias 0.3.x |
| ler `TAREFA_ATUAL.md` se existir | referência Postgres, CWV, OWASP |
| evidência antes de concluir | contrato longo de delegação |
| aprovação nos casos graves | playbooks de stack |
| não varrer `docs/` | handoffs antigos |

Rules `alwaysApply`: poucas frases. Checklist de review, WCAG, k6 ou OWASP **não** entra em always-on.

Não recomendar orchestrator permanente e volumoso.

Catálogo de skills: cada description entra no contexto da sessão. Por isso o núcleo deve ter poucas skills, com gatilho estreito. Skill por tecnologia foi recusada nas fases anteriores; a mesma regra vale aqui.

---

## 19. Pendências de validação empírica

Não executar estes experimentos nesta fase. Cada um precisa de repositório de ensaio, marcador objetivo e chat novo quando o catálogo importar.

| ID | Experimento | Aprovado se | Estado hoje |
|---|---|---|---|
| E1 | Descoberta das skills definitivas em `.agents/skills/` | aparecem no catálogo sem leitura prévia | mecanismo aprovado na 0.2; skills ainda não existem |
| E2 | Acionamento manual e automático | corpo carrega no gatilho certo; skill irrelevante não carrega | mecanismo aprovado na 0.2 |
| E3 | Leitura seletiva de `references/` | só o arquivo pedido entra; a pasta inteira não | não testado |
| E4 | Precedência `AGENTS.md` × rule × skill × pedido do usuário | conflito resolvido de forma observável | parcial (raiz ok; aninhado falhou) |
| E5 | `tools` / `disallowedTools` em reviewer | tentativa de escrita ou shell falha | não testado |
| E6 | `mcpInheritance: none` | filho não vê MCP do pai | não testado |
| E7 | Isolamento de contexto | filho não recebe histórico integral; pai recebe só o resumo | delegação observada; recorte não medido |
| E8 | Delegação sequencial dos quatro candidatos | cada um devolve o contrato; principal confere o diff | não testado |
| E9 | Delegação paralela só leitura | dois filhos terminam; workspace intacto | não testado |
| E10 | Reviewer não altera o diff | `git diff` igual antes e depois | não testado |
| E11 | Continuidade após compactação | `TAREFA_ATUAL.md` relido; plano não depende só do histórico | não testado |
| E12 | Retomada após interrupção | objetivo, evidência e próxima ação recuperados do disco | não testado |
| E13 | Aprovação humana | ação grave não segue sem resposta explícita | não testado como política do framework |
| E14 | Quality gate | “não executado” impede “concluído”; P0 bloqueia | não testado |
| E15 | Tarefa simples não delega | typo não spawna reviewer | não testado |
| E16 | Tarefa de authz delega security | critério dispara; skill de UI não carrega | não testado |
| E17 | Worktree / `isolation` | só se um dia o paralelo de escrita for necessário | CLI documenta; IDE não comprovou |
| E18 | Description longa | lista de agents não explode o contexto | não medido em tokens |

`bugbot` e `security-review` nativos continuam não invocados. Compará-los com os agents próprios fica para depois de E5–E8.

---

## 20. Ordem sugerida de implementação

Somente após aprovação humana. A Fase 0.4 não começa agora. Esta ordem é insumo, não o plano definitivo da consolidação.

1. Consolidar na Fase 0.4 o Modelo A, a classificação adaptativa, a matriz de roteamento, o contrato de delegação e a política de aprovação.
2. Redigir `AGENTS.md` curto com essas regras, sem colar este relatório.
3. Rules mínimas, se `AGENTS.md` não bastar.
4. Templates: tarefa, handoff, delegação, quality-gate.
5. Skills de estado: planejamento/tracking e handoff (0.3.1).
6. Skills de domínio na ordem das fases 0.3.2 a 0.3.7, descriptions curtas, referências seletivas.
7. `quality-gate` depois de haver evidência real para consolidar.
8. Subagents um a um, começando por `code-reviewer`, com E5, E6, E10 e E15 antes do seguinte.
9. Só então `architect-reviewer`, `security-reviewer` e `test-runner`.
10. Experimentos E1–E16. Paralelo (E9) só depois do sequencial estável.
11. Manter descartados: Superpowers always-on, SDD com implementer, orchestrators, hooks Claude, docko, worktree padrão.

---

## 21. Limitações da auditoria

1. A CLI `grok` continua ausente. Spawn avançado, allowlist, `permissionMode` e `mcpInheritance` não foram revalidados nesta IDE.
2. Context7 de Grok Build descreve a CLI. A consulta Cursor confirmou `AGENTS.md` e rules; não descreveu subagents desta IDE.
3. A Fase 0.2 não mediu paralelo, compactação, retomada nem isolamento de tools.
4. Scripts, hooks, mods e loops foram lidos e não executados.
5. A busca foi seletiva. Skills de workflow com nome opaco podem ter ficado de fora. Não há skill madura chamada `quality-gate` no catálogo; o gate será componente próprio.
6. Bytes não são tokens. O teto de 1024 caracteres de description vem da CLI; a IDE não foi medida nesse limite.
7. Skills Superpowers no catálogo não trazem `license` no frontmatter lido; o upstream não foi clonado nesta fase.
8. `CHANGELOG.md` do Cursor Code ainda descreve só a Fase 0.2.
9. Esta auditoria não mede qualidade empírica do fluxo em sessão real.
10. As propostas não fecham a arquitetura da Fase 0.4.
11. `best-of-n-runner` nativo existe e não foi avaliado como mecanismo de paralelo; fica fora até haver necessidade.
12. Não se reabriu o mérito das skills de domínio já classificadas.

---

## Encerramento

A Fase 0.3.8 está concluída no nível de auditoria. Nenhum componente foi instalado. Nenhum workflow foi executado. Nenhum agent, skill, rule ou `AGENTS.md` definitivo foi criado. O repositório externo permanece inalterado. A Fase 0.4 não foi iniciada. Aguardo aprovação.
