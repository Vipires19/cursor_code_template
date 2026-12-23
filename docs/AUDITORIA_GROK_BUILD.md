# Auditoria das capacidades nativas do Grok Build

**Fase:** 0.1  
**Data:** 22 de dezembro de 2026  
**Fonte principal:** Context7, biblioteca `/xai-org/grok-build`  
**Fontes complementares (autorizadas na Fase 0.2):** user-guide oficial em `github.com/xai-org/grok-build`  
**Escopo:** documentar o comportamento nativo antes de incorporar componentes externos ao Cursor Code.

Esta auditoria registra o que a documentação oficial descreve. A validação empírica está em `docs/VALIDACAO_GROK_BUILD.md`.

## 1. Skills

### Estrutura

Cada skill ocupa um diretório próprio com `SKILL.md`: frontmatter YAML e corpo Markdown. `/create-skill` pode criar também `scripts/` e `references/`.

Campos principais:

| Campo | Papel |
|---|---|
| `name`, `description` | Identificação e gatilho de invocação automática |
| `when-to-use` | Frases de gatilho, separadas da `description` |
| `user-invocable` | Padrão `true`; `false` oculta o slash command |
| `disable-model-invocation` | `true` impede invocação automática |
| `allowed-tools` | Ferramentas usadas pela skill |
| `argument-hint` | Dica no autocomplete |
| `model`, `effort` | Overrides de execução |
| `license`, `compatibility`, `metadata` | Metadados |

### Descoberta

A CLI documenta, em ordem de prioridade:

1. `./.grok/skills/` e `./.grok/commands/` (CWD, maior prioridade)
2. `<repo>/.grok/skills/` e `commands/`
3. `~/.grok/skills/` e `commands/`
4. Compatibilidade: `.claude/skills/`, `.cursor/skills/` e equivalentes de usuário
5. `.agents/skills/` e `commands/` em cada nível, junto de `.grok/`
6. Diretórios extras em `[skills] paths`

Nomes iguais são deduplicados: o local de maior prioridade vence. A descoberta de skills **não** usa `.gitignore`, segundo o user-guide `08-skills.md`. Skills vendor do Cursor (`shell`, `canvas`, `statusline`) são filtradas.

Há divergência documental: o README de `xai-grok-shell` afirma que skills de repositório respeitam `.gitignore`. O user-guide afirma o contrário. A Fase 0.2 não conseguiu dirimir isso porque a CLI `grok` não está instalada neste ambiente.

### Invocação

- **Automática:** o modelo casa o prompt com `description` e `when-to-use`.
- **Manual:** `/nome`, se `user-invocable` estiver ativo.
- Colisões com builtins preservam o builtin no nome nu; a skill fica em nome qualificado (`/local:nome`, `/user:nome`, `/plugin:nome`).

`grok inspect` lista skills com origem `project`, `user`, `bundled`, `config`, `server` ou `plugin`.

## 2. Subagents

Subagents são sessões filhas com janela de contexto própria. O pai recebe um resumo ao término. Vêm ligados por padrão.

### Tipos nativos da CLI

| Tipo | Capacidade |
|---|---|
| `general-purpose` | Padrão; ferramentas irrestritas |
| `explore` | Pesquisa; não edita arquivos |
| `plan` | Planejamento; não edita arquivos |

Definições customizadas: Markdown com frontmatter em `.grok/agents/` (projeto) ou `~/.grok/agents/` (usuário). Campos incluem `tools`, `disallowedTools`, `permissionMode`, `skills`, `agentsMd`, `mcpInheritance`.

Personas são overlay só de subagent, em `.grok/personas/*.toml` ou `config.toml`.

Delegação: `spawn_subagent`. Comunicação ativa (`send_subagent_message`) vem desligada. `resume_from` continua um filho já concluído da mesma sessão e do mesmo tipo.

A documentação da CLI diz que o modelo não escolhe os tipos nativos pelo nome; o enum de spawn lista agentes de plugin, projeto ou usuário.

## 3. Rules

Rules de projeto são Markdown injetado no contexto. A documentação afirma que o Grok segue o conteúdo em toda interação daquela árvore.

Diretórios:

- `<dir>/.grok/rules/` — sempre varrido
- `<dir>/.claude/rules/` e `<dir>/.cursor/rules/` — compatibilidade
- `~/.grok/rules/` — home
- `[paths] extra_rule_dirs` — globais

Somente `*.md` diretamente no diretório; subpastas não são varridas. Home carrega primeiro; depois raiz → CWD. Arquivos mais profundos prevalecem. Dentro da pasta, ordem alfabética.

**Lacuna da Fase 0.1, ainda aberta na documentação da CLI:** não há menção a `.mdc`, `alwaysApply` ou `globs`. O código de descoberta citado filtra extensão `.md`.

## 4. Commands

O menu `/` mistura builtins e skills com `user-invocable: true`. Arquivos planos `*.md` em `commands/` viram slash commands (nome = stem), no layout legado do Claude Code.

**Lacuna:** os trechos consultados não descrevem placeholders (`$ARGUMENTS`) nem frontmatter específico de command. O caminho estável documentado é a skill invocável.

## 5. AGENTS.md

Injetado como instruções de projeto no início da conversa.

Locais: `~/.grok/AGENTS.md`, raiz do repositório, CWD. Também reconhece `Agents.md`, `Claude.md`, `CLAUDE.md`, `CLAUDE.local.md`, `AGENT.md`, `AGENTS.md`.

Precedência: arquivo mais profundo vence; instruções diretas de sistema, desenvolvedor ou usuário vencem AGENTS.md. Arquivos ignorados por `.gitignore` são pulados, segundo o user-guide de project rules.

A CLI carrega a cadeia raiz → CWD no início da sessão. Pastas fora dessa cadeia são detectadas quando o agente lê, lista ou edita arquivos nelas.

Há divergência documental sobre limite de tamanho: o user-guide de project rules diz que não há teto; o README do shell menciona truncamento em 10.000 caracteres.

## 6. Contexto e compactação

- `/context` mostra system prompt, mensagens, reasoning/overhead e espaço livre.
- `/compact` comprime o histórico.
- Auto-compact padrão: 85% (`[session] auto_compact_threshold_percent`).
- Turnos antigos são descartados.
- Plan mode é preservado na compactação.
- Se a memória estiver ligada, ela é rebuscada após compactar.
- `/flush` grava resumo da sessão em memória.

**Lacuna:** não há lista fechada do que permanece após compactar (AGENTS.md, rules, skills anunciadas).

## 7. Memória persistente

Opt-in: `[memory] enabled = true` ou `GROK_MEMORY=1`.

Arquivos em `~/.grok/memory/`:

- `MEMORY.md` global
- `<slug>-<hash8>/MEMORY.md` do workspace
- `sessions/` com logs de `/flush`

Busca no primeiro turno e após compactação. A Fase 0.2 não habilita memória.

## 8. Handoff entre agentes e sessões

Não existe artefato nativo chamado handoff. A continuidade usa:

| De → para | Mecanismo |
|---|---|
| Pai → filho | `spawn_subagent` |
| Filho → pai | Resumo |
| Filho → filho | `resume_from` |
| Pai ↔ filho ativo | `send_subagent_message` (opt-in) |
| Sessão → sessão | `/resume`, `-r`, `-c` |
| Sessão → sessão nova | `--fork-session` |
| Sessão → sessões futuras | `/flush` + memória |

## 9. Superfície da CLI versus IDE

A documentação consultada na Fase 0.1 descreve a CLI/TUI `grok`. A IDE observada na Fase 0.2 expõe outra superfície de customização (`.cursor/skills`, `.cursor/rules/*.mdc`, `.cursor/agents`). Essa diferença é tratada empiricamente no relatório de validação.

## 10. Implicações preliminares para o Cursor Code

- O núcleo versionável documentado na CLI é `AGENTS.md` + `.grok/rules/*.md` + `.grok/skills/` + `.grok/agents/`.
- `.agents/` aparece como layout adicional de skills e commands.
- Compatibilidade `.cursor/` e `.claude/` vem ligada por padrão na CLI e pode ser desligada.
- Memória e sessões ficam na máquina, fora do git.
- Não assumir rules condicionais no estilo `.mdc` até validação empírica.
- Não assumir que a IDE e a CLI descobrem os mesmos diretórios.

## 11. Lacunas que a Fase 0.2 deveria fechar

1. Descoberta real de `.agents/skills/`, `.grok/skills/` e `.cursor/skills/`.
2. Precedência de skills com o mesmo nome.
3. Invocação manual e automática.
4. Descoberta de `.grok/agents/`.
5. Carregamento de `.grok/rules/` e suporte a carregamento condicional.
6. Carregamento e precedência de AGENTS.md.
7. Disponibilidade de `grok inspect`.
8. Diferenças CLI versus IDE.
