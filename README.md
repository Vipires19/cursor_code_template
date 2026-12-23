# Cursor Code

Harness modular, reutilizável e versionável de engenharia de software assistida por IA.

Este repositório é a origem do framework. Ele ainda está em fundação documental. **Nenhum componente definitivo foi implementado.** O framework **ainda não está pronto para distribuição.**

## Propósito

Definir um conjunto pequeno, portátil e versionável de instruções, skills, subagents condicionais e documentos de continuidade para o agente de código trabalhar com evidência, aprovação humana proporcional e independência de stack.

O agente principal orquestra. Skills entram sob demanda. Subagents só revisam ou executam suíte autorizada, e somente depois de isolamento comprovado na IDE.

## Objetivos

- Manter um harness de engenharia em Markdown, sem orchestrator, daemon ou memória externa.
- Separar políticas always-on, conhecimento sob demanda, execução, contexto persistente, ferramentas e distribuição.
- Tornar roteamento, aprovação, continuidade e segurança previsíveis.
- Permanecer independente de linguagem, framework, vendor e produto consumidor.
- Distinguir o que a documentação da CLI descreve do que a IDE já comprovou.

## Não objetivos

- Tratar o repositório atual como payload instalável.
- Introduzir skill de stack, quinto reviewer, orchestrator ou motor de workflow.
- Tornar Playwright, Context7, k6, Postgres ou qualquer vendor obrigatório para todo consumidor.
- Distribuir auditorias internas como contexto always-on.
- Declarar eficácia do framework sem validação empírica.

## Arquitetura resumida

A proposta da v1 tem seis camadas. A dependência desce. A camada inferior não redefine política.

1. **Políticas:** `AGENTS.md` curto e rules mínimas em `.cursor/rules/*.mdc`.
2. **Conhecimento:** skills em `.agents/skills/` e referências seletivas.
3. **Execução e revisão:** agente principal; subagents condicionais.
4. **Contexto persistente:** `docs/`, tarefa ativa e handoffs.
5. **Ferramentas:** MCPs e comandos já existentes no consumidor; o framework não instala ferramenta.
6. **Distribuição:** cópia manual controlada, depois da implementação e da validação.

Layout aprovado para uso futuro, ainda **não criado** neste repositório:

- `.agents/skills/`
- `.cursor/agents/`
- `.cursor/rules/`
- `AGENTS.md`
- `docs/`, `templates/`, `scripts/`

`.grok/`, `.claude/` e `.cursor/commands/` não fazem parte da arquitetura v1.

Detalhes: [`docs/ARQUITETURA_CURSOR_CODE_V1.md`](docs/ARQUITETURA_CURSOR_CODE_V1.md).

## Modelo A de orquestração

O agente principal classifica a tarefa, carrega só as skills necessárias, implementa, pede aprovação quando o risco exige e consolida evidência.

Não há skill de orquestração, subagent orchestrator nem workflow programático. A execução sequencial é o padrão. Paralelismo só entra se a IDE o comprovar e o caso for somente leitura sobre artefato estável.

## Inventário aprovado

Escopo da v1, **ainda não implementado**: 17 skills e 4 subagents condicionais.

### Skills CORE

- `task-planning`
- `quality-gate`

### Skills DOMAIN

- `session-handoff`
- `architecture`
- `database-design`
- `api-design`
- `code-review`
- `systematic-debugging`
- `test-design`
- `secure-coding`
- `security-review`
- `threat-modeling`
- `agent-security`
- `frontend-design`
- `accessibility`
- `performance-engineering`
- `observability`

### Subagents condicionais

- `architect-reviewer`
- `code-reviewer`
- `test-runner`
- `security-reviewer`

Os quatro subagents **dependem de validação empírica**. Enquanto `tools`, `disallowedTools`, `permissionMode` e `mcpInheritance` não forem comprovados nesta IDE, a revisão proporcional permanece no agente principal, com a skill correspondente. Autorrevisão não se apresenta como revisão independente.

Inventário e consolidação: [`docs/CONSOLIDACAO_COMPONENTES_V1.md`](docs/CONSOLIDACAO_COMPONENTES_V1.md).

## Compatibilidade atualmente comprovada

Observado na IDE Grok Build / Cursor `3.35.19`, Fase 0.2, com sondas temporárias depois removidas:

- descoberta de skills em `.agents/skills/`, `.grok/skills/` e `.cursor/skills/`;
- invocação automática de skill catalogada e invocação manual pelo menu `/`;
- `disable-model-invocation: true` oculta a skill do catálogo do modelo;
- descoberta e delegação de subagents em `.cursor/agents/` e `.grok/agents/`;
- carregamento de `AGENTS.md` na raiz;
- carregamento de rules `.mdc` em `.cursor/rules/`, inclusive rules condicionais por glob.

Esses resultados valem para o mecanismo observado naquela sessão e naquela versão. Não comprovam as 17 skills definitivas nem os quatro subagents da v1.

Relatório: [`docs/VALIDACAO_GROK_BUILD.md`](docs/VALIDACAO_GROK_BUILD.md).

## Capacidades ainda não comprovadas

Permanecem pendentes, entre outras:

- descoberta e acionamento das 17 skills da v1;
- leitura seletiva de `references/`;
- precedência fina entre `AGENTS.md`, rule, skill e pedido do usuário;
- allowlist `tools` / `disallowedTools`;
- `mcpInheritance`;
- `permissionMode`;
- isolamento de contexto do subagent;
- delegação sequencial e paralela dos agents da v1;
- continuidade após compactação e retomada por arquivo;
- política de aprovação humana do framework;
- Quality Gates;
- roteamento proporcional;
- efeito observável do catálogo de 17 skills.

`AGENTS.md` aninhado não carregou nesta IDE. Rules em `.grok/rules/` não carregaram. A CLI oficial `grok` não está instalada neste ambiente.

O protocolo dos experimentos E1–E18 e dos complementares C1–C4 está em [`docs/PROTOCOLO_VALIDACAO_EMPIRICA.md`](docs/PROTOCOLO_VALIDACAO_EMPIRICA.md). Os experimentos comportamentais ainda não foram executados.

## Estágio atual

Fundação documental. Fases 0.1 a 0.4.3.1 concluídas no nível de auditoria, consolidação, arquitetura e protocolo.

Estado explícito:

- nenhum skill, subagent, rule, `AGENTS.md`, template, script, instalador ou `LICENSE` definitivo foi criado;
- o framework ainda não está pronto para distribuição;
- os subagents dependem de validação empírica;
- a eficácia do framework ainda não foi demonstrada;
- a licença própria permanece pendente (MIT é recomendação, não decisão publicada).

A validação empírica da Fase 0.4.3 ainda não começou. O laboratório previsto é um repositório separado e descartável; ele não substitui este baseline.

## Documentação

| Documento | Conteúdo |
|---|---|
| [`CHANGELOG.md`](CHANGELOG.md) | Histórico das fases |
| [`docs/AUDITORIA_GROK_BUILD.md`](docs/AUDITORIA_GROK_BUILD.md) | Capacidades documentadas da CLI |
| [`docs/VALIDACAO_GROK_BUILD.md`](docs/VALIDACAO_GROK_BUILD.md) | Validação empírica da IDE |
| [`docs/AUDITORIA_CONTEXT_ENGINEERING.md`](docs/AUDITORIA_CONTEXT_ENGINEERING.md) | Fase 0.3.1 |
| [`docs/AUDITORIA_PLANEJAMENTO_ARQUITETURA.md`](docs/AUDITORIA_PLANEJAMENTO_ARQUITETURA.md) | Fase 0.3.2 |
| [`docs/AUDITORIA_QUALIDADE_CODIGO.md`](docs/AUDITORIA_QUALIDADE_CODIGO.md) | Fase 0.3.3 |
| [`docs/AUDITORIA_TESTES_AUTOMATIZADOS.md`](docs/AUDITORIA_TESTES_AUTOMATIZADOS.md) | Fase 0.3.4 |
| [`docs/AUDITORIA_SEGURANCA.md`](docs/AUDITORIA_SEGURANCA.md) | Fase 0.3.5 |
| [`docs/AUDITORIA_FRONTEND_DESIGN_UX.md`](docs/AUDITORIA_FRONTEND_DESIGN_UX.md) | Fase 0.3.6 |
| [`docs/AUDITORIA_PERFORMANCE_ESCALABILIDADE.md`](docs/AUDITORIA_PERFORMANCE_ESCALABILIDADE.md) | Fase 0.3.7 |
| [`docs/AUDITORIA_ORQUESTRACAO_WORKFLOWS.md`](docs/AUDITORIA_ORQUESTRACAO_WORKFLOWS.md) | Fase 0.3.8 |
| [`docs/CONSOLIDACAO_COMPONENTES_V1.md`](docs/CONSOLIDACAO_COMPONENTES_V1.md) | Fase 0.4.1 |
| [`docs/ARQUITETURA_CURSOR_CODE_V1.md`](docs/ARQUITETURA_CURSOR_CODE_V1.md) | Fase 0.4.2 |
| [`docs/PROTOCOLO_VALIDACAO_EMPIRICA.md`](docs/PROTOCOLO_VALIDACAO_EMPIRICA.md) | Fase 0.4.3.1 |

## Licença

A licença própria deste repositório **permanece pendente**. Ausência de `LICENSE` significa que ainda não há concessão publicada de uso.
