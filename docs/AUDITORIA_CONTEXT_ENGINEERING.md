# Auditoria de componentes de Context Engineering

**Fase:** 0.3.1  
**Data:** 22 de dezembro de 2026  
**Repositório principal:** `/home/vipires/projetos/cursor_code`  
**Repositório de referência (somente consulta):** `/home/vipires/projetos/claude-code-templates`  
**Commit analisado:** `51690ba21b6836720b2943f916703c399cfc338e` (`51690ba2`)  
**Assunto do commit:** `release: 1.35.0 with --ade (Rex plugins) (#2255)`  
**Autor do commit:** Daniel Avila  
**Data do commit:** 22 de dezembro de 2026, 16:49:27 -0500  
**Estado do repositório de referência:** `main` alinhado com `origin/main`; árvore limpa após a consulta.

Nenhum componente foi instalado, copiado ou executado. O repositório externo não foi modificado. A Fase 0.3.2 não foi iniciada.

---

## 1. Resumo executivo

O catálogo de referência contém muitos artefatos com nomes de contexto, memória, planejamento e handoff. Poucos são úteis para o Cursor Code nesta IDE.

O padrão que vale preservar é simples: **Markdown versionável no repositório, lido sob demanda**. Isso cobre planejamento, descobertas, progresso e continuidade entre sessões sem memória proprietária, sem MCP extra e sem um segundo sistema de versão paralelo ao Git.

Nenhum componente externo está pronto para cópia literal. Os candidatos úteis exigem adaptação de caminhos, ferramentas, hooks e quantidade de arquivos.

| Classificação | Quantidade | Papel |
|---|---|---|
| ADOTAR | 0 | Nenhum artefato entra sem alteração |
| ADAPTAR | 4 | Ideias de planejamento e handoff, reescritas para o layout aprovado |
| ADIAR | 1 | `context-architecture`, útil quando o framework já tiver código e mecanismos de verificação |
| DESCARTAR | demais | Stubs, duplicatas, memória externa, hooks Claude, orquestração de negócio, agentes com descrição inflada |

Proposta central: um `AGENTS.md` curto; documentos estáveis em `docs/`; no máximo dois artefatos de trabalho (`docs/trabalho/TAREFA_ATUAL.md` e um handoff datado); skills sob demanda em `.agents/skills/`; isolamento pela delegação nativa de subagents.

A necessidade de um sistema externo de memória **não** foi demonstrada. Git, `docs/` e um handoff em Markdown cobrem o que esta fase pediu.

---

## 2. Identificação do commit analisado

| Campo | Valor |
|---|---|
| Caminho | `/home/vipires/projetos/claude-code-templates` |
| HEAD | `51690ba21b6836720b2943f916703c399cfc338e` |
| Abreviação | `51690ba2` |
| Branch | `main` (`main...origin/main`) |
| Mensagem | `release: 1.35.0 with --ade (Rex plugins) (#2255)` |
| Licença do repositório | MIT, Copyright (c) 2025 Daniel (San) Ávila |

A consulta usou só esse commit. Não houve `git pull`, checkout nem alteração de arquivos no repositório de referência.

Licenças específicas encontradas:

| Componente | Licença observada | Atribuição |
|---|---|---|
| Maioria dos arquivos em `cli-tool/components/` | MIT do repositório, sem `LICENSE` próprio | Manter o aviso MIT se houver cópia substancial |
| `context-architecture` | `license: CC-BY-4.0` no frontmatter; fonte `https://context-architecture.dev`; autor Sergio Azócar | Atribuição obrigatória se o texto for reutilizado |
| `memory-discipline`, `remember`, `recall`, `handoff` (productivity) | Apache-2.0 no `source.json`; origem `rohitg00/agentmemory` @ `d82d75da76a93c84a9be7044c8b8a4b18aa5168a` | O `SKILL.md` **não** está vendorizado em `cli-tool/`; o dashboard replica o conteúdo |
| `context-window-management`, `conversation-memory`, `prompt-caching`, `agent-memory-systems` | metadata `vibeship-spawner-skills (Apache 2.0)` | Apache-2.0 se o texto for reutilizado |
| `cc-skill-strategic-compact`, `cc-skill-continuous-learning` | metadata `author: affaan-m`; origem declarada `everything-claude-code` | Corpo da skill é um stub; a licença efetiva do upstream não foi revalidada fora deste repositório |

---

## 3. Metodologia

1. Leitura de `docs/AUDITORIA_GROK_BUILD.md`, `docs/VALIDACAO_GROK_BUILD.md` e `CHANGELOG.md`.
2. Identificação do HEAD do repositório de referência.
3. Consulta ao Context7, biblioteca `/xai-org/grok-build`, sobre skills, subagents, rules, `AGENTS.md` e compactação.
4. Busca seletiva por nome e por termos (`handoff`, `planning`, `memory`, `context`, `compact`, `session`) em `cli-tool/components/`. Índices do dashboard foram usados só para localizar duplicatas e stubs.
5. Leitura dos `SKILL.md`, agents, commands, templates e scripts dos candidatos. Scripts foram lidos; nenhum foi executado.
6. Classificação contra a arquitetura aprovada e contra o comportamento empírico da IDE (Fase 0.2).

Critérios de classificação:

- **ADOTAR:** compatível e útil sem alterações substanciais.
- **ADAPTAR:** útil, mas exige alterações.
- **ADIAR:** potencialmente útil em fase futura.
- **DESCARTAR:** incompatível, redundante ou inadequado.

Impacto de contexto abaixo é **qualitativo**, derivado de tamanho em disco, gatilho de carga e sobreposição. Não é medição de tokens.

Compatibilidade com a IDE atual usa a validação da Fase 0.2:

- Skills descobertas em `.agents/skills/`, `.grok/skills/` e `.cursor/skills/`.
- Corpo da skill lido quando a skill se aplica; o catálogo injeta nome, descrição e caminho.
- Agents descobertos em `.cursor/agents/` e `.grok/agents/`.
- Rules efetivas: `.cursor/rules/*.mdc` com `alwaysApply` e `globs`.
- `AGENTS.md` da raiz carregado; `AGENTS.md` aninhado **não** carregou nesta IDE.
- `.grok/` não é estrutura definitiva.
- Compactação nativa existe na CLI (`/compact`, auto-compact). Nesta IDE o fluxo não depende de `grok inspect`.
- Memória persistente proprietária permanece desligada.

A documentação Context7 descreve sobretudo a CLI. Onde CLI e IDE divergem, prevalece a validação empírica da Fase 0.2.

---

## 4. Inventário dos componentes encontrados

Caminhos relativos a `cli-tool/components/`, salvo indicação.

### 4.1 Lista prioritária

| Nome | Caminho | Tipo | Bytes (arquivo principal) | Classificação |
|---|---|---|---|---|
| concise-planning | `skills/productivity/concise-planning/SKILL.md` | skill | 1 312 | ADAPTAR |
| planning-with-files (productivity) | `skills/productivity/planning-with-files/` | skill + templates + scripts + hooks | SKILL.md 6 641; árvore ~34 722 | ADAPTAR |
| planning-with-files (workflow-automation) | `skills/workflow-automation/planning-with-files/` | skill + reference + examples | SKILL.md 3 876 | DESCARTAR (duplicata mais antiga) |
| session-handoff | `skills/enterprise-communication/session-handoff/` | skill + scripts + evals | SKILL.md 6 307; árvore ~72 166 | ADAPTAR |
| context-architecture | `skills/development/context-architecture/SKILL.md` | skill | 20 097 | ADIAR |
| context-manager (development-tools) | `agents/development-tools/context-manager.md` | agent | 1 981 | DESCARTAR |
| context-manager (expert-advisors) | `agents/expert-advisors/context-manager.md` | agent | 11 736 | DESCARTAR |
| memory-discipline | `skills/productivity/memory-discipline/source.json` | skill stub / plugin externo | 255 no source; SKILL no dashboard ~2 822 | DESCARTAR |
| git-context-controller | `skills/git/git-context-controller/` | skill + script + referência | SKILL.md 6 634; árvore ~11 370 | DESCARTAR |
| context-window-management | `skills/ai-research/context-window-management/SKILL.md` | skill | 1 451 | DESCARTAR |
| workflow-orchestrator | `agents/expert-advisors/workflow-orchestrator.md` | agent | 8 768 | DESCARTAR |
| workflow-orchestrator | `commands/automation/workflow-orchestrator.md` | command | 13 544 | DESCARTAR |
| context7-auto-research | `skills/ai-research/context7-auto-research/SKILL.md` | skill | 1 101 | DESCARTAR |

### 4.2 Outros componentes relevantes

| Nome | Caminho | Tipo | Classificação |
|---|---|---|---|
| planning (AI Maestro) | `skills/ai-maestro/planning/SKILL.md` | skill, 2 894 bytes | ADAPTAR como referência secundária; não instalar a suíte |
| handoff (agentmemory) | `skills/productivity/handoff/source.json` | stub | DESCARTAR |
| remember / recall | `skills/productivity/{remember,recall}/source.json` | stubs | DESCARTAR |
| conversation-memory | `skills/ai-research/conversation-memory/SKILL.md` | skill stub truncado | DESCARTAR |
| prompt-caching | `skills/ai-research/prompt-caching/SKILL.md` | skill stub truncado | DESCARTAR |
| agent-memory-mcp | `skills/ai-research/agent-memory-mcp/SKILL.md` | skill + MCP externo | DESCARTAR |
| agent-memory-systems | `skills/ai-research/agent-memory-systems/SKILL.md` | skill stub truncado | DESCARTAR |
| memory-search (AI Maestro) | `skills/ai-maestro/memory-search/SKILL.md` | skill + instalador | DESCARTAR |
| context7 (agent) | `agents/documentation/context7.md` | agent, 26 161 bytes | DESCARTAR |
| knowledge-synthesizer | `agents/expert-advisors/knowledge-synthesizer.md` | agent, 11 955 bytes | DESCARTAR |
| multi-agent-coordinator | `agents/expert-advisors/multi-agent-coordinator.md` | agent, 10 951 bytes | DESCARTAR |
| task-distributor | `agents/expert-advisors/task-distributor.md` | agent, 12 028 bytes | DESCARTAR |
| agent-organizer | `agents/expert-advisors/agent-organizer.md` | agent, 12 524 bytes | DESCARTAR |
| context-prime | `commands/utilities/context-prime.md` | command, 234 bytes | DESCARTAR |
| session-learning-capture | `commands/team/session-learning-capture.md` | command | DESCARTAR |
| memory-spring-cleaning | `commands/team/memory-spring-cleaning.md` | command | DESCARTAR |
| optimize-memory-usage | `commands/performance/optimize-memory-usage.md` | command | DESCARTAR (é memória de runtime da aplicação, não contexto do agente) |
| cc-skill-strategic-compact | `skills/development/cc-skill-strategic-compact/` | skill stub + hook Claude | DESCARTAR |
| cc-skill-continuous-learning | `skills/development/cc-skill-continuous-learning/` | skill stub + script | DESCARTAR |
| memory-integration | `mcps/integration/memory-integration.json` | MCP `npx` | DESCARTAR |
| memory-ward | `mcps/devtools/memory-ward.json` | MCP | DESCARTAR |
| idle-compaction-early / off | `settings/environment/idle-compaction-*.json` | settings Claude Code | DESCARTAR |
| context-timeline | `hooks/monitoring/context-timeline.*` | hook Claude, script 52 625 bytes | DESCARTAR |
| ccx-handoff-statusline | `settings/statusline/ccx-handoff-statusline.*` | statusline Claude | DESCARTAR |
| context-monitor | `settings/statusline/context-monitor.*` | statusline Claude | DESCARTAR |

Duplicatas confirmadas:

- `planning-with-files` em `productivity/` (v2.1.2, três arquivos, hooks) e em `workflow-automation/` (padrão `notes.md`, sem scripts).
- `context-manager` em `development-tools/` e `expert-advisors/`.
- `workflow-orchestrator` como agent e como command, com finalidades diferentes.
- Handoff em `session-handoff` (completo) e `productivity/handoff` (só `source.json` do agentmemory).
- Planejamento em `concise-planning`, `planning-with-files` e `ai-maestro/planning`.

---

## 5. Análise individual

Tamanhos são bytes em disco. Impacto de contexto é estimativa qualitativa.

### 5.1 concise-planning — ADAPTAR

- **Caminho:** `skills/productivity/concise-planning/SKILL.md`
- **Tipo:** skill
- **Finalidade:** transformar um pedido de plano em checklist atômico.
- **Estrutura:** um único `SKILL.md` (1 312 bytes). Frontmatter: `name`, `description`. Sem `license`, scripts ou hooks.
- **Dependências:** nenhuma.
- **Scripts/hooks:** nenhum.
- **Ferramentas Claude:** nenhuma no arquivo.
- **Compatibilidade:** alta. O formato coincide com o `SKILL.md` que a IDE já descobriu.
- **Licença:** MIT do repositório.
- **Impacto de contexto:** baixo se a skill for lida só quando houver pedido de plano. A instrução “Read README.md, docs, and relevant code” pode inflar a leitura se for seguida ao pé da letra.
- **Segurança:** baixa. Não executa comandos.
- **Sobreposição:** `planning-with-files`, `ai-maestro/planning`, plan mode nativo.
- **Sobreposição nativa:** a IDE já planeja em conversa; falta persistência em arquivo.
- **Adaptação:** gravar o plano em `docs/trabalho/TAREFA_ATUAL.md`; limitar a leitura inicial a `AGENTS.md` e aos documentos citados; não varrer `docs/` inteiro; incluir validação e o que ficou de fora.
- **Benefício:** plano curto, revisável e versionável, alinhado ao fluxo de aprovação por fase.
- **Justificativa:** o texto é pequeno e portátil, mas o Cursor Code precisa persistir o plano e evitar carga indiscriminada de documentação.

### 5.2 planning-with-files (productivity) — ADAPTAR

- **Caminho:** `skills/productivity/planning-with-files/`
- **Tipo:** skill
- **Finalidade:** memória de trabalho em disco com `task_plan.md`, `findings.md` e `progress.md`.
- **Estrutura:** `SKILL.md` 6 641; `reference.md` 8 066; `examples.md` 4 426; três templates (3 561 + 4 613 + 4 001); `scripts/init-session.sh` 2 254; `scripts/check-complete.sh` 1 160.
- **Frontmatter:** `name`, `description`, `user-invocable: true`, `allowed-tools` com nomes Claude (`Read`, `Write`, `Edit`, `Bash`, `Glob`, `Grep`, `WebFetch`, `WebSearch`), bloco `hooks` (`SessionStart`, `PreToolUse`, `PostToolUse`, `Stop`), `metadata.version: 2.1.2`.
- **Dependências:** `${CLAUDE_PLUGIN_ROOT}`; hooks do Claude Code.
- **Scripts:** `init-session.sh` cria os três arquivos na raiz do projeto se não existirem. `check-complete.sh` falha o Stop hook enquanto houver fase incompleta.
- **Compatibilidade:** o Markdown da skill é legível; hooks, `allowed-tools` Claude e `CLAUDE_PLUGIN_ROOT` não são o contrato validado nesta IDE.
- **Licença:** MIT do repositório. `reference.md` cita princípios Manus; isso é material de referência, não um mecanismo a copiar.
- **Impacto:** médio a alto se os três arquivos, a skill, a referência e os hooks forem carregados juntos. Os templates são verbosos (comentários WHAT/WHY/WHEN).
- **Segurança:** scripts locais de escrita; `check-complete.sh` pressiona o agente a não encerrar com fases abertas, o que conflita com o fluxo de aprovação humana. Hooks em todo `Write|Edit|Bash` aumentam ruído e superfície de execução.
- **Sobreposição:** `concise-planning`, `ai-maestro/planning`, `session-handoff`, `git-context-controller`.
- **Sobreposição nativa:** compactação e retomada de sessão existem; persistência versionável no git continua sendo responsabilidade do repositório.
- **Adaptação:** um arquivo de tarefa; templates em `templates/`; sem hooks; sem scripts na primeira versão; diretório `docs/trabalho/`, não a raiz; skill sob demanda.
- **Benefício:** o princípio “contexto volátil / disco persistente” é o núcleo certo para o Cursor Code.
- **Justificativa:** a ideia é a mais alinhada desta auditoria; a embalagem Claude, os três arquivos na raiz e o Stop hook impedem adoção direta.

### 5.3 planning-with-files (workflow-automation) — DESCARTAR

- **Caminho:** `skills/workflow-automation/planning-with-files/`
- **Tipo:** skill (variante)
- **Finalidade:** o mesmo padrão Manus, com `task_plan.md`, `notes.md` e um entregável.
- **Estrutura:** `SKILL.md` 3 876; `reference.md` 3 478; `examples.md` 4 426. Sem scripts.
- **Frontmatter:** só `name` e `description`.
- **Classificação:** DESCARTAR como artefato a adaptar. É duplicata menos completa. Serve só como evidência de versão alternativa.
- **Justificativa:** manter duas skills com o mesmo `name` colide com a deduplicação observada na Fase 0.2.

### 5.4 session-handoff — ADAPTAR

- **Caminho:** `skills/enterprise-communication/session-handoff/`
- **Tipo:** skill
- **Finalidade:** documento de passagem entre sessões, com retomada, validação e encadeamento.
- **Estrutura:** `SKILL.md` 6 307; `README.md` 7 033; template 3 963; checklist 2 782; quatro scripts Python (3 813 a 13 721); evals (~24 060). Árvore ~72 166 bytes.
- **Frontmatter:** `name` e `description` longa, com gatilhos de criação e retomada.
- **Dependências:** Python 3; Git para metadados.
- **Scripts:** `create_handoff.py` grava em `.claude/handoffs/` e chama `git` via `subprocess`. `list_handoffs.py`, `validate_handoff.py` (placeholders, seções, padrões de segredo, arquivos citados) e `check_staleness.py` (idade, commits, arquivos alterados).
- **Ferramentas Claude:** caminho `.claude/handoffs/`.
- **Compatibilidade:** o fluxo CREATE/RESUME é portátil; o diretório e os scripts não devem ser copiados.
- **Licença:** MIT do repositório; não há `LICENSE` próprio na pasta.
- **Impacto:** alto se README, evals, template completo e scripts entrarem no contexto. O template sozinho já é longo para carga automática.
- **Segurança:** scripts locais; `validate_handoff.py` procura padrões de segredo, o que é desejável. `create_handoff.py` registra caminho do projeto, branch e arquivos modificados. Risco principal: handoff verboso demais ou com segredo se a validação for omitida. Os scripts não foram executados nesta auditoria.
- **Sobreposição:** `planning-with-files` (`progress.md`), `git-context-controller` (`CONTEXT --full`), agentmemory `handoff`.
- **Sobreposição nativa:** retomada de chat não substitui um artefato versionável para outra sessão ou outra pessoa.
- **Adaptação:** template curto em `templates/`; destino `docs/handoffs/`; skill manual ou sob demanda; sem evals; validação de segredos pode virar checklist, e script só em `scripts/` numa fase futura, depois de revisão.
- **Benefício:** continuidade entre sessões com próximo passo explícito, decisões e bloqueios.
- **Justificativa:** o problema que resolve é real; a árvore atual é pesada, presa a `.claude/` e redundante se o plano da tarefa já existir.

### 5.5 context-architecture — ADIAR

- **Caminho:** `skills/development/context-architecture/SKILL.md`
- **Tipo:** skill
- **Finalidade:** auditoria de repositório para tornar afirmações verificáveis (nove princípios; `AGENTS.md` em fronteiras; mecanismos que falham quando a afirmação deixa de ser verdadeira).
- **Estrutura:** um `SKILL.md` de 20 097 bytes.
- **Frontmatter:** `name`, `description` longa, `license: CC-BY-4.0`, `metadata` com fonte, autor e versão `0.3.0`.
- **Dependências:** nenhuma de runtime. Pressupõe linter, testes e CI no repositório alvo.
- **Scripts/hooks:** nenhum.
- **Compatibilidade:** o Markdown carrega. A recomendação de `AGENTS.md` aninhado **não** funciona nesta IDE (Fase 0.2, teste 10 parcial). Rules path-scoped existem em `.cursor/rules/*.mdc`.
- **Licença:** CC-BY-4.0; atribuição obrigatória.
- **Impacto:** alto se a skill for autoinvocada; 20 KB de metodologia em toda tarefa de “deixar o repo agent-ready”.
- **Segurança:** baixa em execução; risco de processo é reestruturação ampla demais.
- **Sobreposição:** `AGENTS.md`, rules, docs de arquitetura.
- **Sobreposição nativa:** a IDE já injeta `AGENTS.md` da raiz.
- **Adaptação futura:** extrair só o que couber no Cursor Code (documento curto, afirmações verificáveis, `AGENTS.md` enxuto) sem importar a skill inteira nem `AGENTS.md` aninhado.
- **Benefício futuro:** disciplina contra documentação mentirosa, quando houver código e testes.
- **Justificativa do adiamento:** o repositório ainda não tem código de produto; a skill é grande; `AGENTS.md` aninhado não carregou; CC-BY exige atribuição. Os princípios podem informar o desenho sem adotar o componente agora.

### 5.6 context-manager (development-tools) — DESCARTAR

- **Caminho:** `agents/development-tools/context-manager.md`
- **Tipo:** agent
- **Finalidade:** capturar decisões, briefar o próximo agente e manter índice de contexto.
- **Estrutura:** 1 981 bytes. Frontmatter: `name`, `description`, `tools: Read, Write, Edit, TodoWrite`.
- **Compatibilidade:** agents em `.cursor/agents/` foram descobertos na Fase 0.2. `TodoWrite` é ferramenta Claude. Os tetos “&lt; 500 tokens” e “&lt; 2000 tokens” são alvos do texto, não medições.
- **Impacto:** baixo a médio como subagent; a descrição entra na lista de delegação.
- **Sobreposição:** arquivos de tarefa e handoff; subagent `explore` nativo.
- **Justificativa:** um agente extra para “gerir contexto” duplica o que um Markdown bem nomeado já faz, e introduz estado implícito (“store in memory”) sem definir o arquivo.

### 5.7 context-manager (expert-advisors) — DESCARTAR

- **Caminho:** `agents/expert-advisors/context-manager.md`
- **Tipo:** agent
- **Finalidade declarada:** estado compartilhado entre agentes. O corpo descreve cache, replicação, SLA 99,9% e retrieval &lt; 100 ms.
- **Estrutura:** 11 736 bytes. Description com vários blocos `<example>` longos.
- **Impacto:** alto na lista de agents, porque a description é enorme.
- **Justificativa:** é um persona de sistemas distribuídos, não um gestor de contexto de sessão. Duplicata de nome com a versão menor. Inadequado ao Cursor Code.

### 5.8 memory-discipline — DESCARTAR

- **Caminho no source:** `skills/productivity/memory-discipline/source.json` (o `SKILL.md` não está em `cli-tool/components/`).
- **Conteúdo consultado:** réplica em `dashboard/public/component-content/skills/productivity/memory-discipline.json`.
- **Tipo:** skill de plugin `agentmemory`.
- **Finalidade:** recall antes da tarefa, save em pontos de decisão, lições.
- **Dependências:** ferramentas `memory_recall`, `memory_save`, MCP, daemon, possíveis credenciais (`AGENTMEMORY_SECRET`, tokens de workspace). O troubleshooting da réplica descreve leitura de segredo local.
- **Licença:** Apache-2.0, Rohit Ghumare.
- **Compatibilidade:** depende de plugin e MCP não instalados e fora do escopo.
- **Segurança:** alta. Credenciais, store externo, risco de gravar histórico privado.
- **Justificativa:** memória externa sem necessidade demonstrada; conteúdo nem sequer está no source tree; a fase proíbe habilitar memória proprietária e acessar credenciais.

### 5.9 git-context-controller — DESCARTAR

- **Caminho:** `skills/git/git-context-controller/`
- **Tipo:** skill
- **Finalidade:** “memória” versionada em `.GCC/` com COMMIT, BRANCH, MERGE, CONTEXT e log OTA.
- **Estrutura:** `SKILL.md` 6 634; `references/file_formats.md` 3 212; `scripts/gcc_init.sh` 1 524.
- **Frontmatter:** `name`, `description` com gatilhos `/gcc`.
- **Script:** cria `.GCC/main.md`, `metadata.yaml`, `commit.md`, `log.md`, `branches/`.
- **Compatibilidade:** arquivos Markdown seriam legíveis; o modelo duplica o Git.
- **Impacto:** alto ao longo do tempo: log OTA, commits paralelos e `metadata.yaml` com árvore de arquivos.
- **Segurança:** o script só cria diretórios e arquivos locais. O risco é de processo: segundo histórico, fácil de divergir do Git real.
- **Sobreposição:** Git, `docs/`, handoff, planning-with-files.
- **Justificativa:** o repositório já versiona Markdown. Um VCS paralelo aumenta redundância e consumo de contexto na recuperação (`CONTEXT --full` lê o roadmap inteiro).

### 5.10 context-window-management — DESCARTAR

- **Caminho:** `skills/ai-research/context-window-management/SKILL.md`
- **Tipo:** skill
- **Estrutura:** 1 451 bytes. Corpo truncado no meio da frase (“Your cor”).
- **Finalidade:** persona genérica de context engineering para aplicações LLM.
- **Compatibilidade:** o arquivo carregaria; o conteúdo não instrui o agente desta IDE.
- **Sobreposição:** compactação nativa; disciplina de leitura seletiva no `AGENTS.md`.
- **Justificativa:** stub incompleto, voltado a produto LLM, sem procedimento verificável para o Cursor Code.

### 5.11 workflow-orchestrator (agent) — DESCARTAR

- **Caminho:** `agents/expert-advisors/workflow-orchestrator.md`
- **Tipo:** agent
- **Finalidade:** workflows de negócio, sagas, compensação, SLA.
- **Estrutura:** 8 768 bytes; description com exemplos longos.
- **Justificativa:** fora do escopo de Context Engineering de sessão. Description cara. Não isola contexto de desenvolvimento.

### 5.12 workflow-orchestrator (command) — DESCARTAR

- **Caminho:** `commands/automation/workflow-orchestrator.md`
- **Tipo:** command
- **Finalidade:** criar e executar workflows com cron, Docker, webhooks.
- **Frontmatter:** `allowed-tools`, `argument-hint`, `description`. Corpo usa `$ARGUMENTS`, `` !`comando` `` e `@arquivo`, sintaxe de command do Claude Code.
- **Estrutura:** 13 544 bytes.
- **Segurança:** o command pede inspeção de crontab, processos e execução shell.
- **Compatibilidade:** commands planos em `commands/` existem na CLI; a Fase 0.2 não validou esse command. A arquitetura aprovada não inclui `.cursor/commands/` como estrutura definitiva de skills.
- **Justificativa:** orquestração de automação, não gestão de contexto. Sintaxe e tamanho inadequados.

### 5.13 context7-auto-research — DESCARTAR

- **Caminho:** `skills/ai-research/context7-auto-research/SKILL.md`
- **Tipo:** skill
- **Estrutura:** 1 101 bytes. Instrui `npx skills add -g BenedictKing/context7-auto-research` e chave de API opcional.
- **Compatibilidade:** o Context7 MCP já está disponível neste ambiente (`user-context7`).
- **Segurança:** instalação global e possível chave de API.
- **Sobreposição nativa:** MCP Context7 e a regra de consultar docs antes de afirmar APIs.
- **Justificativa:** stub de instalação; duplica capacidade já presente; a fase proíbe instalar componentes externos.

### 5.14 planning (AI Maestro) — ADAPTAR (referência, não a suíte)

- **Caminho:** `skills/ai-maestro/planning/SKILL.md`
- **Tipo:** skill, 2 894 bytes.
- **Finalidade:** o mesmo padrão de três arquivos, gravados em `docs_dev/` ou `$AIMAESTRO_PLANNING_DIR`.
- **Dependências:** nenhuma para o modo standalone. O texto promove a plataforma AI Maestro.
- **Compatibilidade:** boa como Markdown. Três arquivos ainda são demais.
- **Justificativa:** confirma que o padrão de arquivos pode viver em `docs/` sem hooks. Não justifica instalar AI Maestro. A adaptação deve fundir esta ideia com `concise-planning` e `planning-with-files`, não copiar as três skills.

### 5.15 Demais componentes — DESCARTAR

| Componente | Motivo principal |
|---|---|
| `productivity/handoff`, `remember`, `recall` | Só `source.json`; plugin agentmemory; Apache-2.0; memória externa |
| `conversation-memory`, `prompt-caching`, `agent-memory-systems` | Stubs truncados; desenho de produto LLM; Apache-2.0 |
| `agent-memory-mcp` | Clone, `npm install` e MCP server; memória externa |
| `ai-maestro/memory-search` | Instalador e CozoDB; busca em histórico fora do git |
| agent `context7` | 26 161 bytes; nomes de tools Claude/MCP (`mcp_context7_*`, `agent/runSubagent`); o MCP já existe |
| `knowledge-synthesizer`, `multi-agent-coordinator`, `task-distributor`, `agent-organizer` | Descriptions enormes; coordenação genérica; isolamento nativo já existe via subagents |
| `context-prime` | Lista arquivos rastreados em toda carga; sintaxe `psub` de fish; oposto de recuperação seletiva |
| `session-learning-capture`, `memory-spring-cleaning` | Commands Claude com `` !`find` ``; escrevem em `CLAUDE.md` |
| `optimize-memory-usage` | Otimização de RAM da aplicação |
| `cc-skill-strategic-compact` | Stub + hook em `~/.claude/settings.json` |
| `cc-skill-continuous-learning` | Stub + script de sessão |
| MCP `memory-integration` / `memory-ward` | `npx` de servidor de memória |
| `idle-compaction-*` | Variáveis de ambiente do Claude Code |
| `context-timeline` | Hook SessionStart/PreToolUse; daemon HTTP local; lê JSONL do Claude |
| statuslines de handoff/contexto | UI do Claude Code |

---

## 6. Matriz comparativa

Legenda de impacto: B baixo, M médio, A alto. Qualitativo.

| Componente | Tipo | Persistência em git | Carga sob demanda | Dependência externa | Adaptação necessária | Impacto | Classe |
|---|---|---|---|---|---|---|---|
| concise-planning | skill | não, no original | sim | não | destino do plano; leitura seletiva | B | ADAPTAR |
| planning-with-files (productivity) | skill | sim, na raiz | parcial (hooks) | hooks Claude | um arquivo; sem hooks/scripts | M/A | ADAPTAR |
| planning-with-files (workflow) | skill | sim | sim | não | n/a (duplicata) | M | DESCARTAR |
| session-handoff | skill | sim, em `.claude/` | sim | Python, Git | template curto; `docs/handoffs/` | A | ADAPTAR |
| context-architecture | skill | indireta | deveria ser | CI/linter no alvo | reduzir; sem AGENTS.md aninhado | A | ADIAR |
| context-manager (dev-tools) | agent | indefinida | delegação | TodoWrite | n/a | B/M | DESCARTAR |
| context-manager (expert) | agent | não | delegação | não | n/a | A | DESCARTAR |
| memory-discipline | skill/plugin | não | não (recall sempre) | agentmemory, credenciais | n/a | A | DESCARTAR |
| git-context-controller | skill | sim, `.GCC/` | parcial | script init | n/a | A | DESCARTAR |
| context-window-management | skill | não | sim | não | n/a | B | DESCARTAR |
| workflow-orchestrator agent | agent | não | delegação | não | n/a | A | DESCARTAR |
| workflow-orchestrator command | command | workflows JSON | manual | shell, cron | n/a | A | DESCARTAR |
| context7-auto-research | skill | não | auto | npx, API key | n/a | B | DESCARTAR |
| ai-maestro/planning | skill | sim, `docs_dev/` | sim | suíte opcional | fundir no desenho de um arquivo | B/M | ADAPTAR (referência) |

---

## 7. Mapa de sobreposição

```
Pedido de plano
  concise-planning --------+
  planning-with-files -----+--> plano da tarefa
  ai-maestro/planning -----+

Estado da tarefa em disco
  task_plan.md / findings.md / progress.md   (planning-with-files)
  notes.md                                   (variante workflow)
  docs_dev/*                                 (AI Maestro)
  docs/trabalho/TAREFA_ATUAL.md              (proposta)

Continuidade entre sessões
  session-handoff
  productivity/handoff (agentmemory)
  git-context-controller CONTEXT --full
  context-manager agent
  retomada nativa de chat

Memória de longo prazo
  docs/ + Git
  memory-discipline / remember / recall
  agent-memory-mcp / memory-integration
  conversation-memory
  ai-maestro/memory-search

Janela de contexto
  compactação nativa da IDE/CLI
  context-window-management (stub)
  cc-skill-strategic-compact (hook Claude)
  idle-compaction-* (settings Claude)
  context-prime (carga ampla)

Documentação para o agente
  AGENTS.md (raiz; validado)
  context-architecture (AGENTS.md aninhado; não carregou nesta IDE)
  .cursor/rules/*.mdc (validado)

Docs de biblioteca
  Context7 MCP (já disponível)
  context7-auto-research
  agent context7

Delegação / isolamento
  subagents nativos (explore, generalPurpose, ...)
  .cursor/agents/
  multi-agent-coordinator / task-distributor / agent-organizer
```

Sobreposição nativa relevante:

| Necessidade | Já existe na IDE | Componente externo redundante |
|---|---|---|
| Instruções permanentes | `AGENTS.md` da raiz; rules `.mdc` | context-architecture como skill always-on |
| Isolar pesquisa | subagent `explore` | context-manager, multi-agent-coordinator |
| Compactar histórico | compactação nativa | stubs de context-window e hooks Claude |
| Docs de biblioteca | MCP Context7 | context7-auto-research e agent context7 |
| Versionar conhecimento | Git + `docs/` | `.GCC/`, agentmemory |

O que a IDE **não** substitui: um artefato versionável de tarefa atual e um handoff curto para a próxima sessão. A retomada de chat não é o mesmo que um arquivo no repositório.

---

## 8. Riscos e incompatibilidades

1. **Cópia literal de skills Claude.** `allowed-tools` com nomes Claude, `hooks`, `${CLAUDE_PLUGIN_ROOT}`, `$ARGUMENTS`, `` !`cmd` `` e `.claude/handoffs/` não são o contrato validado nesta IDE.
2. **Colisão de nomes.** Duas `planning-with-files` e dois `context-manager`. A Fase 0.2 mostrou deduplicação por nome, com `.cursor/skills/` vencendo. Skills definitivas devem ter nome único em `.agents/skills/`.
3. **Carga permanente.** Rules `alwaysApply` e `AGENTS.md` entram em toda interação. Colocar planejamento, handoff ou os 20 KB de `context-architecture` aí infla todas as sessões.
4. **`AGENTS.md` aninhado.** `context-architecture` recomenda `AGENTS.md` em fronteiras. Nesta IDE o aninhado não foi injetado.
5. **Três arquivos de planejamento na raiz.** Poluem o repositório e duplicam `docs/`.
6. **Stop hook de `planning-with-files`.** Impede encerrar com fases abertas; conflita com pausa e aprovação humana.
7. **Handoff com segredos.** Sem revisão, o documento pode capturar tokens, URLs com senha ou `.env`.
8. **Memória externa.** agentmemory, MCP memory e AI Maestro pedem instalação, daemon e, em alguns fluxos, credenciais. Fora das restrições e sem necessidade demonstrada.
9. **Segundo VCS (`.GCC/`).** Diverge do Git e cresce sem limite útil.
10. **Descriptions infladas.** Agents expert-advisors gastam contexto só por existirem na lista de delegação.
11. **Scripts não auditados em execução.** Esta fase leu scripts e não os rodou. Qualquer script futuro em `scripts/` precisa de revisão própria.
12. **Licenças mistas.** MIT do catálogo, CC-BY-4.0 em `context-architecture`, Apache-2.0 em skills agentmemory e vibeship. Cópia exige preservar avisos.
13. **`context-prime`.** Carrega a lista de arquivos do projeto de uma vez; recuperação deixa de ser seletiva.
14. **Instalação global.** `npx skills add -g` e `npx -y @modelcontextprotocol/server-memory` alteram o ambiente. Proibido nesta fase e desnecessário.

---

## 9. Recomendações de adoção e adaptação

### 9.1 O que não fazer

- Não copiar nenhum diretório do catálogo para `.agents/skills/` ou `.cursor/agents/` no estado atual.
- Não instalar agentmemory, AI Maestro, MCP de memória ou a skill `context7-auto-research`.
- Não criar `.GCC/`, `.claude/handoffs/` nem três arquivos de plano na raiz.
- Não colocar o corpo das skills de planejamento ou handoff em `AGENTS.md` ou em rule `alwaysApply`.
- Não habilitar memória persistente proprietária.

### 9.2 O que adaptar depois da aprovação

Fundir as ideias úteis em **duas skills próprias**, pequenas, em `.agents/skills/`:

1. **Planejamento de tarefa** — origem conceitual: `concise-planning` + `planning-with-files` + `ai-maestro/planning`.  
   Grava um único `docs/trabalho/TAREFA_ATUAL.md`. Sem hooks. Sem scripts na primeira versão.

2. **Handoff de sessão** — origem conceitual: template e checklist de `session-handoff`.  
   Grava `docs/handoffs/AAAA-MM-DD-<slug>.md`. Skill preferencialmente manual (`disable-model-invocation: true`) para não disparar sozinha. Sem evals. Sem Python na primeira versão.

`context-architecture` permanece adiada. No máximo, uma frase em `AGENTS.md`: documentos em `docs/` são a fonte persistente; não inventar estrutura que o repositório não tenha.

### 9.3 Onde cada tipo de informação deve viver

| Informação | Onde | Quando entra no contexto |
|---|---|---|
| Papel do Cursor Code, layout aprovado, fluxo de fases, o que não carregar | `AGENTS.md` | Sempre; texto curto |
| Convenções permanentes ou por glob | `.cursor/rules/*.mdc` | Sempre ou ao ler o glob; rules mínimas |
| Arquitetura, decisões, auditorias, validações | `docs/` | Só quando a tarefa citar ou a skill mandar ler o arquivo certo |
| Plano, descobertas e progresso da tarefa corrente | `docs/trabalho/TAREFA_ATUAL.md` | No início da tarefa e antes de decisões; skill de planejamento |
| Passagem para outra sessão | `docs/handoffs/` | Só ao pausar ou retomar |
| Modelos de tarefa e handoff | `templates/` | Quando a skill for aplicada |
| Instalação e validação futuras | `scripts/` | Execução explícita; ainda não nesta fase |
| Histórico de mudanças do framework | `CHANGELOG.md` | Quando a tarefa for release ou auditoria de fase |

`AGENTS.md` **não** deve conter: auditorias inteiras, changelog, plano da tarefa, handoff, lista de todos os docs, nem o texto das skills.

Skills **não** devem duplicar o `AGENTS.md`. Elas descrevem o procedimento e apontam para o arquivo.

`docs/` **não** deve ser lido por inteiro no início da sessão.

### 9.4 Sistema enxuto de contexto persistente

Sim: Markdown versionável é suficiente.

Arquivos estáveis sugeridos, sem criar agora:

- `AGENTS.md` — instruções gerais.
- `docs/CONTEXTO.md` — o que o projeto é, estado atual, restrições. Curto.
- `docs/DECISOES.md` — decisões técnicas com data e motivo. Evita espalhar ADR em vários sítios.
- `docs/trabalho/TAREFA_ATUAL.md` — única tarefa ativa: objetivo, escopo, plano, descobertas, progresso, próximo passo, bloqueios.
- `docs/handoffs/` — só quando houver pausa real; o handoff aponta para `TAREFA_ATUAL.md` em vez de recopiar o plano.
- Relatórios de fase já existentes em `docs/` permanecem consultáveis, não always-on.

Regras contra redundância:

- Uma tarefa ativa, um arquivo.
- Handoff não replica `docs/CONTEXTO.md` nem a auditoria.
- Descoberta que vale para o projeto sai de `TAREFA_ATUAL.md` e entra em `docs/DECISOES.md` ou `docs/CONTEXTO.md`.
- Encerrada a tarefa, `TAREFA_ATUAL.md` é arquivado ou substituído; o handoff antigo não vira segunda fonte da verdade.

Recuperação seletiva: `AGENTS.md` diz **quais** arquivos ler. A skill lê só esses. Busca (`grep`) entra quando o nome do arquivo não for conhecido.

Delegação: pesquisa ampla vai para o subagent `explore` nativo. O pai recebe o resumo. Não é necessário um agent `context-manager`.

---

## 10. Proposta de integração entre os componentes selecionados

Nada disto será implementado nesta fase.

```
Início da sessão
  IDE injeta AGENTS.md (curto) e rules alwaysApply (mínimas)
  AGENTS.md aponta: se houver docs/trabalho/TAREFA_ATUAL.md, ler esse arquivo
                    se o usuário pedir retomada, ler o handoff mais recente

Pedido de plano ou tarefa com vários passos
  skill de planejamento (sob demanda)
  lê templates/tarefa-atual.md
  escreve ou atualiza docs/trabalho/TAREFA_ATUAL.md
  não lê docs/ inteiro

Durante a implementação
  atualizar só TAREFA_ATUAL.md
  decisões estáveis -> docs/DECISOES.md
  pesquisa isolada -> subagent explore

Pausa ou fim de sessão
  skill de handoff (manual)
  lê templates/handoff.md
  escreve docs/handoffs/... apontando para TAREFA_ATUAL.md
  sem scripts na primeira versão

Retomada
  ler handoff mais recente + TAREFA_ATUAL.md
  conferir git status / diff
  não recarregar auditorias salvo se a tarefa for sobre elas
```

Integração com o layout aprovado:

| Peça | Caminho |
|---|---|
| Skills adaptadas | `.agents/skills/planejamento-tarefa/` e `.agents/skills/handoff-sessao/` (nomes finais na implementação) |
| Agents | nenhum agent novo de contexto |
| Rules | no máximo uma rule curta se `AGENTS.md` não bastar; preferir `AGENTS.md` |
| Templates | `templates/tarefa-atual.md`, `templates/handoff.md` |
| Docs de trabalho | `docs/trabalho/`, `docs/handoffs/` |
| Scripts | adiados; validação de handoff só depois de haver arquivos reais |

`context7-auto-research` não entra. Consulta a docs de biblioteca continua no MCP já disponível, quando a tarefa for sobre uma biblioteca.

---

## 11. Limitações da auditoria

1. A CLI oficial `grok` continua ausente; compatibilidade de commands e hooks da CLI não foi reexecutada.
2. Context7 descreve principalmente a CLI. Rules `.mdc` e o não carregamento de `AGENTS.md` aninhado vêm da Fase 0.2, não do Context7.
3. Scripts do repositório externo foram lidos e não executados. Comportamento em runtime não foi observado.
4. `memory-discipline`, `remember`, `recall` e `productivity/handoff` não têm `SKILL.md` em `cli-tool/components/`. O texto de `memory-discipline` veio da réplica do dashboard, no mesmo repositório e commit.
5. Não houve varredura completa dos milhares de arquivos do catálogo. A busca foi seletiva por nome e termo. Componentes de contexto com nomes opacos podem ter ficado de fora.
6. Tamanhos em bytes não foram convertidos em tokens.
7. Licenças de upstream fora deste repositório (por exemplo `everything-claude-code`) não foram baixadas.
8. O dashboard e `docs/components.json` do repositório externo são índices gerados; a fonte da análise foi `cli-tool/components/`, com o dashboard só para stubs e localização.
9. Esta auditoria não mede qualidade empírica das skills em sessão real. Isso cabe a uma fase posterior, depois da adaptação.

---

## 12. Ordem sugerida de implementação

Somente após aprovação humana. A Fase 0.3.2 não começa agora.

1. Redigir `AGENTS.md` curto: layout, fases, ponteiros de leitura seletiva, proibição de varrer `docs/`.
2. Criar `docs/CONTEXTO.md` e `docs/DECISOES.md` mínimos, com o estado já aprovado nas Fases 0.1 e 0.2.
3. Criar `templates/tarefa-atual.md` e `templates/handoff.md` enxutos.
4. Escrever a skill de planejamento em `.agents/skills/`, gravando só `docs/trabalho/TAREFA_ATUAL.md`.
5. Escrever a skill de handoff em `.agents/skills/`, preferencialmente manual, gravando em `docs/handoffs/`.
6. Validar descoberta e invocação dessas duas skills na IDE, no mesmo rigor da Fase 0.2.
7. Só então considerar um script em `scripts/` para checar placeholders e padrões de segredo no handoff.
8. Adiar `context-architecture` até existir código e mecanismos de verificação no repositório.
9. Manter descartados: memória externa, `.GCC/`, agents de orquestração, commands Claude, hooks e statuslines.

---

## Encerramento

A Fase 0.3.1 está concluída no nível de auditoria. Nenhum componente foi instalado. A Fase 0.3.2 não foi iniciada. Aguardo aprovação.
