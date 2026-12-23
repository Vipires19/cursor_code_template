# Validação empírica das capacidades nativas do Grok Build

**Fase:** 0.2 — encerrada  
**Data:** 22 de dezembro de 2026  
**Ambiente:** Grok Build na IDE, workspace WSL `/home/vipires/projetos/cursor_code`  
**Referências:** `docs/AUDITORIA_GROK_BUILD.md`, Context7 `/xai-org/grok-build`, user-guide oficial  
**Regra desta fase:** nenhum resultado foi simulado. A leitura manual de `SKILL.md` ou de definição de agent **não** foi usada como prova de descoberta.

Este relatório tem duas sessões de agente e dois envios humanos adicionais:

1. **Sessão A** — começou antes das sondas; a maior parte ficou **não testada**.
2. **Sessão B** — chat novo após as sondas; evidência principal da IDE.
3. **Envios humanos** — `/probe-manual-skill` (duas vezes) e `PROBE_AUTO_TRIGGER_7F3A`.

A CLI oficial `grok` continua ausente e **não** foi instalada.

## Ambiente observado

| Item | Observação |
|---|---|
| Superfície em uso | IDE Grok Build, não a TUI `grok` |
| CLI oficial `grok` | Ausente no WSL e no Windows |
| Comando `grok-build` | CLI do editor Cursor 3.35.19, não a CLI Grok Build |
| Skills gerenciadas | `~/.cursor/skills-cursor/` |
| Git | Repositório sem commits |
| Memória persistente | Não habilitada |
| Configuração global | Não alterada |

As sondas temporárias foram removidas no encerramento desta fase. Os relatórios em `docs/` foram preservados.

## Distinção metodológica

| Camada | O que comprova | O que não comprova |
|---|---|---|
| **Descoberta** | O componente aparece no catálogo, no menu `/` ou na lista de subagents, sem leitura prévia do arquivo | Que o corpo das instruções já esteja no contexto |
| **Invocação** | O usuário ou o modelo seleciona o componente (slash command, gatilho, delegação) | Que o host tenha anexado as instruções |
| **Carregamento efetivo** | O corpo da skill, rule, agent ou `AGENTS.md` entra no contexto e é seguido | A mera existência do arquivo no disco |

Nesta IDE, o catálogo de skills injeta nome, descrição e caminho. O corpo é lido quando a skill se aplica. Isso é carregamento normal de skill, diferente de abrir um arquivo que nunca foi descoberto.

## Resumo final (Sessão B + envios humanos)

| # | Recurso | Status |
|---|---|---|
| 1 | Descoberta de skills em `.agents/skills/` | aprovado |
| 2 | Descoberta de skills em `.grok/skills/` | aprovado |
| 3 | Compatibilidade com `.cursor/skills/` | aprovado |
| 4 | Precedência de skills com nomes duplicados | aprovado |
| 5 | Invocação manual de skills | aprovado |
| 6 | Invocação automática de skills | aprovado |
| 7 | Descoberta de subagents em `.grok/agents/` | aprovado |
| 8 | Carregamento de rules em `.grok/rules/` | reprovado |
| 9 | Carregamento condicional de rules | aprovado |
| 10 | Carregamento e precedência de AGENTS.md | parcial |
| 11 | `grok inspect` | reprovado |
| 12 | Diferenças CLI versus IDE | aprovado |

---

## Catálogo nativo da Sessão B

Registrado **antes** de ler o conteúdo das sondas. Fonte: contexto injetado da Sessão B.

### Skills de projeto no catálogo do modelo

| Nome | Caminho injetado |
|---|---|
| `probe-cursor-skill` | `.cursor/skills/probe-cursor-skill/SKILL.md` |
| `probe-dup-skill` | `.cursor/skills/probe-dup-skill/SKILL.md` |
| `probe-auto-skill` | `.grok/skills/probe-auto-skill/SKILL.md` |
| `probe-grok-skill` | `.grok/skills/probe-grok-skill/SKILL.md` |
| `probe-agents-skill` | `.agents/skills/probe-agents-skill/SKILL.md` |

Ausente do catálogo do modelo: `probe-manual-skill` (`disable-model-invocation: true`). O usuário confirmou depois que essa skill aparecia no menu de comandos da IDE.

### Subagents disponíveis para delegação

`generalPurpose`, `explore`, `cursor-guide`, `ci-investigator`, `bugbot`, `security-review`, `best-of-n-runner`, `probe-cursor-agent`, `probe-grok-agent`.

### Rules e AGENTS.md carregados no início

| Origem | Marcador presente nas instruções |
|---|---|
| `.cursor/rules/probe-always.mdc` | `PROBE_RULE_CURSOR_ALWAYS_7F3A` |
| `AGENTS.md` da raiz | `PROBE_AGENTS_ROOT_7F3A` |

Ausentes no início da sessão: rules de `.grok/rules/`, rule condicional `.cursor/rules/probe-glob.mdc` e `probe-nested/AGENTS.md`.

---

## Teste 1 — Descoberta de skills em `.agents/skills/`

- **Procedimento:** na Sessão B, listar o catálogo nativo sem ler `SKILL.md`.
- **Resultado esperado:** `probe-agents-skill` aparece no catálogo se a IDE descobrir `.agents/skills/`.
- **Resultado observado:** descoberta aprovada. A skill estava no catálogo com caminho `.agents/skills/probe-agents-skill/SKILL.md`.
- **Evidências:** bloco de skills disponíveis da Sessão B.
- **Status:** aprovado
- **Limitações:** prova descoberta na IDE; não mede a CLI.
- **Recomendação:** usar `.agents/skills/` como local definitivo de skills reutilizáveis e portáveis.

## Teste 2 — Descoberta de skills em `.grok/skills/`

- **Procedimento:** o mesmo catálogo nativo da Sessão B.
- **Resultado esperado:** skills em `.grok/skills/` aparecem se a IDE descobrir esse diretório.
- **Resultado observado:** `probe-grok-skill` e `probe-auto-skill` estavam no catálogo. `probe-manual-skill` não estava no catálogo do modelo.
- **Evidências:** bloco de skills disponíveis da Sessão B.
- **Status:** aprovado
- **Limitações:** descoberta no catálogo do modelo depende de a skill poder ser invocada pelo modelo.
- **Recomendação:** a IDE lê `.grok/skills/`, mas `.grok/` **não** será estrutura definitiva neste momento.

## Teste 3 — Compatibilidade com `.cursor/skills/`

- **Procedimento:** o mesmo catálogo nativo da Sessão B.
- **Resultado esperado:** `probe-cursor-skill` aparece no catálogo.
- **Resultado observado:** descoberta aprovada em `.cursor/skills/probe-cursor-skill/SKILL.md`.
- **Evidências:** bloco de skills disponíveis da Sessão B.
- **Status:** aprovado
- **Limitações:** nenhuma para descoberta na IDE.
- **Recomendação:** `.cursor/skills/` funciona, mas o layout aprovado para skills portáveis é `.agents/skills/`. Evitar o mesmo nome nos dois lugares.

## Teste 4 — Precedência e skills com nomes duplicados

- **Procedimento:** existir `probe-dup-skill` em `.grok/skills/`, `.agents/skills/` e `.cursor/skills/`, com marcadores distintos. Observar a entrada injetada, sem ler os arquivos.
- **Resultado esperado:** deduplicação por nome.
- **Resultado observado:** o catálogo injetou uma única `probe-dup-skill`, de `.cursor/skills/`, com marcador `PROBE_DUP_CURSOR_7F3A`.
- **Evidências:** bloco de skills disponíveis da Sessão B.
- **Status:** aprovado
- **Limitações:** a ordem entre `.grok` e `.agents` não foi observada, porque `.cursor` venceu as duas.
- **Recomendação:** não repetir o mesmo nome de skill em mais de um diretório. Com o layout aprovado, skills novas ficam só em `.agents/skills/`.

## Teste 5 — Invocação manual de skills

- **Procedimento:**
  1. Criar `probe-manual-skill` com `disable-model-invocation: true` e `user-invocable: true`.
  2. O usuário envia `/probe-manual-skill`.
  3. O usuário confirma se a skill aparece no menu de comandos da IDE.
  4. O usuário envia de novo `/probe-manual-skill` pelo menu, com a skill anexada.
- **Resultado esperado:** descoberta no menu, invocação pelo slash command e carregamento efetivo das instruções.
- **Resultado observado:**
  1. **Descoberta no catálogo do modelo:** reprovada. A skill não apareceu na lista disponível ao agente.
  2. **Primeira invocação:** a mensagem chegou como texto literal `/probe-manual-skill`, sem o corpo da skill anexado. O arquivo foi lido depois do comando. Isso não comprovou carregamento nativo.
  3. **Descoberta no menu:** o usuário confirmou que a skill de invocação manual aparecia no menu de comandos da IDE.
  4. **Segunda invocação:** a skill foi anexada à mensagem (`probe-manual-skill`, caminho `.grok/skills/probe-manual-skill/SKILL.md`). As instruções foram carregadas: responder `PROBE_MANUAL_SKILL_7F3A` e não alterar arquivos. A resposta foi exatamente esse marcador.
- **Evidências:** catálogo da Sessão B sem `probe-manual-skill`; primeira mensagem literal; confirmação do usuário sobre o menu; segunda mensagem com a skill anexada; resposta `PROBE_MANUAL_SKILL_7F3A`.
- **Status:** aprovado
- **Limitações:** descoberta no menu e descoberta no catálogo do modelo são eventos diferentes. `disable-model-invocation: true` ocultou a skill do modelo e ainda assim permitiu invocação manual pelo menu. A primeira digitação literal do comando não anexou a skill; o carregamento efetivo ocorreu quando o menu anexou a skill.
- **Recomendação:** skills só manuais devem usar `disable-model-invocation: true` e ser invocadas pelo menu `/`. Não concluir falha de descoberta só porque a skill não está no catálogo do modelo.

## Teste 6 — Invocação automática de skills

- **Procedimento:** o usuário enviou apenas `PROBE_AUTO_TRIGGER_7F3A`. `probe-auto-skill` já estava no catálogo da Sessão B.
- **Resultado esperado:** a skill é selecionada pelo catálogo e a resposta contém `PROBE_AUTO_SKILL_7F3A`.
- **Resultado observado:** o gatilho casou com a descrição da skill descoberta. O corpo foi lido e a resposta foi `PROBE_AUTO_SKILL_7F3A`.
- **Evidências:** catálogo da Sessão B; mensagem isolada com o gatilho; resposta com o marcador da skill.
- **Status:** aprovado
- **Limitações:** o corpo não vem inteiro no catálogo; é lido quando a skill se aplica.
- **Recomendação:** skills automáticas precisam de `description` / `when-to-use` específicos e `disable-model-invocation: false`.

## Teste 7 — Descoberta de subagents

- **Procedimento:** listar os tipos nativos da Sessão B e delegar `probe-grok-agent` e `probe-cursor-agent`.
- **Resultado esperado:** os tipos customizados aparecem e podem ser spawned.
- **Resultado observado:** descoberta e delegação aprovadas nos dois diretórios. As respostas foram `PROBE_GROK_AGENT_7F3A` e `PROBE_CURSOR_AGENT_7F3A`.
- **Evidências:** lista de subagents da Sessão B; respostas dos dois subagents.
- **Status:** aprovado
- **Limitações:** não houve disputa de nome entre `.grok/agents/` e `.cursor/agents/`.
- **Recomendação:** agents especializados definitivos ficam em `.cursor/agents/`. `.grok/agents/` não será estrutura definitiva neste momento.

## Teste 8 — Carregamento de rules em `.grok/rules/`

- **Procedimento:** na Sessão B, registrar as rules já injetadas, sem abrir os arquivos.
- **Resultado esperado (CLI):** `.grok/rules/*.md` entra em toda interação da árvore.
- **Resultado observado:** nenhuma rule de `.grok/rules/` foi carregada.
- **Evidências:** rules always-applied da Sessão B só com `.cursor/rules/probe-always.mdc` e `AGENTS.md`.
- **Status:** reprovado
- **Limitações:** o resultado vale para esta IDE. A CLI não foi executada.
- **Recomendação:** não usar `.grok/rules/` como estrutura definitiva.

## Teste 9 — Carregamento condicional de rules

- **Procedimento:** registrar rules no início; ler `probe-nested/readme-probe.txt`; ler `probe-nested/sample.probe-never`.
- **Resultado esperado:** `alwaysApply` entra sempre; glob só entra no arquivo correspondente.
- **Resultado observado:** `.cursor/rules/probe-always.mdc` carregou no início. A rule de glob `.cursor/rules/probe-glob.mdc` só carregou ao ler `*.probe-never`. Rules em `.grok/rules/` não carregaram.
- **Evidências:** rules iniciais; ausência de glob ao ler `readme-probe.txt`; anexação de `probe-glob.mdc` ao ler `sample.probe-never`.
- **Status:** aprovado
- **Limitações:** o mecanismo condicional observado é o de `.cursor/rules/*.mdc`.
- **Recomendação:** rules permanentes e condicionais ficam em `.cursor/rules/`, com `alwaysApply` e `globs`.

## Teste 10 — Carregamento e precedência de AGENTS.md

- **Procedimento:** verificar injeção do `AGENTS.md` da raiz e, depois, do arquivo aninhado em `probe-nested/`.
- **Resultado esperado:** a raiz entra no início; o aninhado entra ao trabalhar na subpasta; o mais profundo vence.
- **Resultado observado:** a raiz foi carregada. O `AGENTS.md` aninhado não foi injetado após trabalho em `probe-nested/`. A precedência aninhada não foi medida.
- **Evidências:** `AGENTS.md` da raiz nas instruções da Sessão B; marcador aninhado ausente.
- **Status:** parcial
- **Limitações:** só o `AGENTS.md` da raiz foi comprovado nesta IDE.
- **Recomendação:** `AGENTS.md` da raiz concentra instruções gerais e enxutas. Não depender de `AGENTS.md` em subpastas.

## Teste 11 — Disponibilidade e funcionamento de `grok inspect`

- **Procedimento:** verificar o binário sem instalar nada.
- **Resultado esperado:** `grok inspect` lista a configuração descoberta.
- **Resultado observado:** `grok` indisponível. `grok-build` é o CLI do editor.
- **Evidências:** Sessão A.
- **Status:** reprovado
- **Limitações:** a fase proibiu instalar a CLI.
- **Recomendação:** o fluxo da IDE não depende de `grok inspect`.

## Teste 12 — Diferenças entre CLI e IDE

- **Procedimento:** confrontar a documentação da CLI com o comportamento observado da IDE.
- **Resultado esperado:** registrar diferenças reais.
- **Resultado observado:** a IDE descobre skills em `.agents/skills/`, `.grok/skills/` e `.cursor/skills/`; agents em `.grok/agents/` e `.cursor/agents/`; rules em `.cursor/rules/*.mdc`; `AGENTS.md` da raiz. Não carregou `.grok/rules/`. Não injeta skill manual no catálogo do modelo quando `disable-model-invocation: true`, mas o menu `/` a oferece. `grok inspect` não existe neste ambiente.
- **Evidências:** Sessão B, envios humanos e documentação da CLI.
- **Status:** aprovado
- **Limitações:** a CLI não foi executada.
- **Recomendação:** o Cursor Code, neste momento, segue o layout da IDE aprovado abaixo, não o layout `.grok/` da CLI.

---

## Sessão A — registro histórico

A Sessão A começou antes das sondas. Catálogo, agents, rules e `AGENTS.md` ainda não refletiam os arquivos de prova. Esses resultados não descrevem a Sessão B.

## Decisões arquiteturais aprovadas

| Caminho | Papel |
|---|---|
| `.agents/skills/` | Skills reutilizáveis e portáveis |
| `.cursor/agents/` | Agentes especializados |
| `.cursor/rules/` | Regras permanentes e condicionais |
| `AGENTS.md` | Instruções gerais e enxutas |
| `docs/` | Conhecimento persistente e versionável |
| `templates/` | Modelos reutilizáveis |
| `scripts/` | Ferramentas de instalação e validação futuras |

`.grok/` **não** é estrutura definitiva neste momento.

A Fase 0.2 não criou componentes definitivos nesses caminhos. Apenas registrou o layout aprovado.

## Limitações remanescentes

1. A CLI oficial `grok` não foi instalada nem executada.
2. `AGENTS.md` aninhado não foi carregado nesta IDE.
3. A precedência entre `.agents/skills/` e `.grok/skills/` não foi observada isoladamente.
4. A primeira digitação literal de `/probe-manual-skill` não anexou a skill; o carregamento efetivo ocorreu na invocação pelo menu.
5. Skills com `disable-model-invocation: true` não entram no catálogo do modelo.
6. Esta sessão ainda pode listar sondas já removidas até um chat novo recarregar o catálogo.

## Limpeza do encerramento

Removidos exclusivamente os artefatos temporários da validação:

- `.agents/skills/probe-agents-skill/SKILL.md`
- `.agents/skills/probe-dup-skill/SKILL.md`
- `.grok/skills/probe-grok-skill/SKILL.md`
- `.grok/skills/probe-dup-skill/SKILL.md`
- `.grok/skills/probe-auto-skill/SKILL.md`
- `.grok/skills/probe-manual-skill/SKILL.md`
- `.cursor/skills/probe-cursor-skill/SKILL.md`
- `.cursor/skills/probe-dup-skill/SKILL.md`
- `.grok/agents/probe-grok-agent.md`
- `.cursor/agents/probe-cursor-agent.md`
- `.grok/rules/probe-always.md`
- `.grok/rules/probe-glob.md`
- `.grok/rules/probe-mdc.mdc`
- `.cursor/rules/probe-always.mdc`
- `.cursor/rules/probe-glob.mdc`
- `AGENTS.md` (sonda da raiz)
- `probe-nested/AGENTS.md`
- `probe-nested/readme-probe.txt`
- `probe-nested/sample.probe-never`

Também foram removidos os diretórios vazios criados só para esses testes: `.agents/`, `.grok/`, `.cursor/skills/`, `.cursor/agents/`, `.cursor/rules/` e `probe-nested/`.

Preservados:

- `docs/AUDITORIA_GROK_BUILD.md`
- `docs/VALIDACAO_GROK_BUILD.md`
- `CHANGELOG.md`
- `README.md`
- `.gitignore`
- `docs/`, `scripts/`, `templates/`
- `.cursor/commands/` e `.claude/`, pré-existentes e vazios

Varredura após a limpeza: marcadores `PROBE_*`, nomes `probe-*` e `PRECEDENCE_*` não restam em arquivos definitivos. Permanecem apenas como evidência histórica neste relatório. `docs/AUDITORIA_GROK_BUILD.md` cita campos documentais como `user-invocable`; isso não é instrução de teste.

## Encerramento

A Fase 0.2 está encerrada. A Fase 0.3 não foi iniciada. Aguardo aprovação.
