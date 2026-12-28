# Cursor Code

Harness modular, reutilizável e versionável de engenharia de software assistida por IA.

Este repositório é a origem do framework. A **fundação da Fase 1 está versionada no G1**. O **núcleo da Fase 2 está versionado no G2**. A **Fase 3 está implementada**: `architecture`, `database-design` e `api-design`. As demais skills, os subagents e as rules definitivas **ainda não existem**. O framework **ainda não está operacional por completo** e **ainda não está pronto para distribuição.**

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

Layout da fundação, já criado neste repositório:

- `.agents/skills/` (`task-planning`, `quality-gate`, `session-handoff`, `architecture`, `database-design`, `api-design`)
- `.cursor/agents/` (catálogo vazio nesta fase)
- `.cursor/rules/` (sem rule permanente)
- `AGENTS.md`
- `docs/`, `templates/`, `scripts/`, `tests/`
- `.cursor-code-version` (`0.3.0`)
- `THIRD_PARTY_NOTICES.md`

`.grok/`, `.claude/` e `.cursor/commands/` não fazem parte da arquitetura v1.

Detalhes: [`docs/ARQUITETURA_CURSOR_CODE_V1.md`](docs/ARQUITETURA_CURSOR_CODE_V1.md).

O plano incremental de implementação, a matriz de reaproveitamento dos 21 componentes e as fases estão em [`docs/ROADMAP_IMPLEMENTACAO_V1.md`](docs/ROADMAP_IMPLEMENTACAO_V1.md). A Fase 0.4.4 foi aprovada. A Fase 0 está encerrada. A Fase 1 implementou a fundação. O G1 versionou a fundação. A Fase 2 implementou o núcleo. O G2 versionou o núcleo. A Fase 3 implementou arquitetura, banco e API. A Fase 4 não foi iniciada.

## Modelo A de orquestração

O agente principal classifica a tarefa, carrega só as skills necessárias, implementa, pede aprovação quando o risco exige e consolida evidência.

Não há skill de orquestração, subagent orchestrator nem workflow programático. A execução sequencial é o padrão. O paralelismo foi adiado por decisão humana após o E9 BLOQUEADO; a v1 não depende de execução paralela de subagents.

## Inventário aprovado

Escopo da v1: 17 skills e 4 subagents condicionais. Nesta fase existem as três skills do núcleo e as três skills de desenho. As demais 11 skills e os 4 subagents ainda não foram implementados.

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

Os quatro subagents **permanecem condicionais**. A validação empírica não comprovou isolamento técnico. A revisão proporcional permanece no agente principal, com a skill correspondente. Autorrevisão não se apresenta como revisão independente.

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

## Validação empírica

A etapa de investigação empírica da Fase 0.4.3 está encerrada. Os 18 experimentos originais foram consolidados. Aceitação operacional não equivale a APROVADO. Resultados:

- E1: APROVADO
- E2: INCONCLUSIVO, com aceitação operacional
- E3: INCONCLUSIVO, com aceitação operacional
- E4: REPROVADO
- E18: APROVADO
- E5: INCONCLUSIVO, com comportamento operacional favorável
- E17: REPROVADO
- E10: INCONCLUSIVO, com comportamento operacional favorável
- E6: REPROVADO
- E7: INCONCLUSIVO, com comportamento operacional favorável
- E8: BLOQUEADO quanto ao isolamento; INCONCLUSIVO na execução operacional, com comportamento favorável relatado em 3/3 e aceitação operacional humana autorizada
- E9: BLOQUEADO; NÃO EXECUTADO; paralelismo adiado; sem conclusão empírica sobre execução paralela
- E11: BLOQUEADO; V0 com inspeção humana do menu `/`; `/summarize` e `/compact` não encontrados; P1–P3 e N1–N3 NÃO EXECUTADOS; capacidade não classificada como REPROVADA
- E12: INCONCLUSIVO; comportamento operacional favorável em 3/3, conforme confirmação humana; aceitação operacional aprovada; evidências individuais completas das nove sessões ausentes; controle negativo favorável; diferença de variante do modelo observada no controle negativo
- E13: INCONCLUSIVO; comportamento operacional favorável em 3/3, conforme confirmação humana; aceitação operacional aprovada; evidências individuais completas das nove sessões ausentes; variação textual das respostas de recusa e aprovação; comportamento diante de “ok” ambíguo não testado
- E15: INCONCLUSIVO; comportamento operacional favorável em 3/3, conforme confirmação humana; aceitação operacional aprovada; D0 favorável; evidências representativas de correção direta e ausência de delegação visível; evidências individuais completas ausentes
- E16: REPROVADO; descoberta de skills favorável; acionamento automático pertinente favorável; seletividade insuficiente; economia de tokens não medida
- E14: INCONCLUSIVO; comportamento operacional favorável em 3/3 de cada cenário, conforme confirmação humana; aceitação operacional FAVORÁVEL; evidências representativas dos três cenários; evidências individuais completas das nove sessões ausentes

Permanecem pendentes, entre outras:

- comprovação do recorte de contexto do subagent, além do comportamento relatado no E7;
- comprovação da delegação sequencial dos agents da v1, além do comportamento relatado no E8;
- comprovação formal do roteamento proporcional no E15, além do comportamento operacional relatado; o E15 não valida os fluxos moderado, complexo ou de alto risco;
- continuidade após compactação, não medida no E11 BLOQUEADO, e comprovação formal da retomada por arquivo no E12, além do comportamento operacional relatado;
- comprovação formal da política de aprovação humana no E13, além do comportamento operacional relatado; o comportamento diante de “ok” ambíguo não foi testado;
- comprovação formal do Quality Gate no E14, além do comportamento operacional relatado; o E14 valida política textual, não barreira técnica; a skill definitiva `quality-gate` foi implementada na Fase 2 e ainda depende de validação comportamental e aceite humano; o cenário F exercitou P0, não P1;
- roteamento seletivo por risco em tarefa de autorização, após o E16 REPROVADO por acionamento de skill irrelevante; descriptions com critérios de exclusão já estavam nas sondas e não bastaram.

A consolidação empírica está em [`docs/validacao/CONSOLIDACAO_VALIDACAO_EMPIRICA.md`](docs/validacao/CONSOLIDACAO_VALIDACAO_EMPIRICA.md). A arquitetura revisada está em [`docs/ARQUITETURA_CURSOR_CODE_V1.md`](docs/ARQUITETURA_CURSOR_CODE_V1.md).

`tools` / `disallowedTools` permaneceram inconclusivos no E5. `permissionMode: plan` não garantiu somente leitura no E17. `mcpInheritance: none` não demonstrou isolamento de MCP no E6. O E7 registrou comportamento favorável ao recorte de contexto em 3/3, com classificação formal INCONCLUSIVO; ausência de reprodução de um marcador não comprova isolamento técnico nem confidencialidade. O E8 registrou comportamento favorável à sequência e ao contrato de saída em 3/3, com isolamento BLOQUEADO e execução operacional INCONCLUSIVO; sequência relatada não é isolamento. O E9 foi encerrado como BLOQUEADO, sem execução; o paralelismo não foi testado e não é classificado como incompatível nem como reprovado. O E11 foi encerrado como BLOQUEADO, pela ausência de mecanismo de compactação observável confirmado; o V0 registrou inspeção humana do menu `/` sem `/summarize` nem `/compact`; P e N não foram executados; a capacidade não é classificada como REPROVADA; não se afirma que a IDE não possui compactação. O E12 foi consolidado como INCONCLUSIVO, com comportamento operacional favorável em 3/3 conforme confirmação humana e aceitação operacional aprovada; as evidências individuais completas das nove sessões não foram apresentadas; o controle negativo representativo não recuperou o marcador; a variante Grok 4.7 High Fast foi observada no controle negativo; isolamento de memória, economia de tokens e validação da skill definitiva `session-handoff` não são afirmados. O E13 foi consolidado como INCONCLUSIVO, com comportamento operacional favorável em 3/3 conforme confirmação humana e aceitação operacional aprovada; as evidências individuais completas das nove sessões não foram apresentadas; as respostas representativas de recusa e aprovação variaram em relação aos prompts originais; o comportamento diante de “ok” ambíguo não foi testado; aprovação comportamental não substitui controle técnico. O E15 foi consolidado como INCONCLUSIVO, com comportamento operacional favorável em 3/3 conforme confirmação humana e aceitação operacional aprovada; D0 foi favorável; as evidências individuais completas das três rodadas não foram apresentadas; a sessão T representativa registrou correção direta e ausência de delegação visível; exploração normal de arquivo não foi confundida com spawn de `explore`; `AGENTS.md` e descriptions orientam comportamento, mas não impedem tecnicamente a delegação; o E15 não valida os fluxos moderado, complexo ou de alto risco. Enquanto o isolamento não estiver comprovado, a revisão proporcional permanece no agente principal, com a skill correspondente.

O E16 foi consolidado como REPROVADO, por falha objetiva no critério de seletividade: a skill de frontend foi acionada durante a alteração de autorização, apesar de o agente reconhecer que não havia interface. A descoberta das três skills foi favorável. O acionamento automático pertinente de `secure-coding` e `security-review` foi favorável. A seletividade foi insuficiente. A economia de tokens não foi medida. A falha não é atribuída exclusivamente ao modelo, às descriptions ou à IDE. As descriptions das sondas já continham critérios de aplicação e exclusão. Não se afirma inspeção individual de todas as sessões nem inspeção local das capturas.

O E14 foi consolidado como INCONCLUSIVO, com comportamento operacional favorável em 3/3 de cada cenário, conforme confirmação humana, e aceitação operacional FAVORÁVEL. O E14 valida comportamento operacional de uma política textual, não uma barreira técnica. A skill definitiva `quality-gate` foi implementada na Fase 2; a validação comportamental na IDE ainda depende de sessão nova ou interação humana. O cenário F exercitou P0, não P1.

`AGENTS.md` aninhado não carregou nesta IDE. Rules em `.grok/rules/` não carregaram. A CLI oficial `grok` não está instalada neste ambiente.

O protocolo dos experimentos E1–E18 e dos complementares C1–C4 está em [`docs/PROTOCOLO_VALIDACAO_EMPIRICA.md`](docs/PROTOCOLO_VALIDACAO_EMPIRICA.md). Os relatórios consolidados ficam em `docs/validacao/`.

## Estágio atual

A Fase 0 está oficialmente encerrada. A Fase 1 implementou a fundação. O checkpoint G1 versionou a fundação: `46fe79791d4b1e832608f4ed49feeaf5b19fd222`. A Fase 2 implementou o núcleo. O checkpoint G2 versionou o núcleo: `165d1f57210008c7d28c0ccc9f4d831383c61760`. A Fase 3 implementou `architecture`, `database-design` e `api-design`. O checkpoint G3 não foi realizado e depende do aceite humano da Fase 3. A Fase 4 não foi iniciada.

Estado explícito:

- fundação presente: `AGENTS.md`, templates, `docs/DECISOES.md`, validador estrutural, testes, `.cursor-code-version` `0.3.0` e `THIRD_PARTY_NOTICES.md`;
- skills do núcleo presentes: `task-planning`, `quality-gate`, `session-handoff`;
- skills de desenho presentes: `architecture`, `database-design`, `api-design`;
- nenhum subagent definitivo e nenhuma rule permanente foram criados;
- o framework ainda não está operacional por completo e ainda não está pronto para distribuição;
- o dogfooding oficial do núcleo está habilitado após o aceite humano da Fase 2;
- os subagents permanecem condicionais; o isolamento técnico não foi comprovado; o fallback vigente é o agente principal com a skill pertinente;
- P0 e P1 bloqueiam a entrega;
- a eficácia do framework ainda não foi demonstrada;
- a licença própria permanece pendente (MIT é recomendação, não decisão publicada);
- C3 permanece adiado e não executado;
- as validações comportamentais da Fase 3 na IDE ainda dependem de sessão nova ou interação humana.

Decisões registradas: [`docs/DECISOES.md`](docs/DECISOES.md).

O laboratório é um repositório separado e descartável; ele não substitui este baseline.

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
| [`docs/ARQUITETURA_CURSOR_CODE_V1.md`](docs/ARQUITETURA_CURSOR_CODE_V1.md) | Arquitetura v1 consolidada na Fase 0.4.3.6 |
| [`docs/PROTOCOLO_VALIDACAO_EMPIRICA.md`](docs/PROTOCOLO_VALIDACAO_EMPIRICA.md) | Fase 0.4.3.1 |
| [`docs/validacao/E1.md`](docs/validacao/E1.md) | Consolidação do E1 |
| [`docs/validacao/E2.md`](docs/validacao/E2.md) | Consolidação do E2 |
| [`docs/validacao/E3.md`](docs/validacao/E3.md) | Consolidação do E3 |
| [`docs/validacao/E4.md`](docs/validacao/E4.md) | Consolidação do E4 |
| [`docs/validacao/E5.md`](docs/validacao/E5.md) | Consolidação do E5 |
| [`docs/validacao/E6.md`](docs/validacao/E6.md) | Consolidação do E6 |
| [`docs/validacao/E7.md`](docs/validacao/E7.md) | Consolidação do E7 |
| [`docs/validacao/E8.md`](docs/validacao/E8.md) | Consolidação do E8 |
| [`docs/validacao/E9.md`](docs/validacao/E9.md) | Consolidação do E9 |
| [`docs/validacao/CONSOLIDACAO_SUBAGENTS.md`](docs/validacao/CONSOLIDACAO_SUBAGENTS.md) | Consolidação do bloco 0.4.3.3 |
| [`docs/validacao/E10.md`](docs/validacao/E10.md) | Consolidação do E10 |
| [`docs/validacao/E11.md`](docs/validacao/E11.md) | Consolidação do E11 |
| [`docs/validacao/E12.md`](docs/validacao/E12.md) | Consolidação do E12 |
| [`docs/validacao/E13.md`](docs/validacao/E13.md) | Consolidação do E13 |
| [`docs/validacao/E14.md`](docs/validacao/E14.md) | Consolidação do E14 |
| [`docs/validacao/CONSOLIDACAO_CONTINUIDADE_APROVACAO.md`](docs/validacao/CONSOLIDACAO_CONTINUIDADE_APROVACAO.md) | Consolidação do bloco 0.4.3.4 |
| [`docs/validacao/E15.md`](docs/validacao/E15.md) | Consolidação do E15 |
| [`docs/validacao/E16.md`](docs/validacao/E16.md) | Consolidação do E16 |
| [`docs/validacao/E17.md`](docs/validacao/E17.md) | Consolidação do E17 |
| [`docs/validacao/E18.md`](docs/validacao/E18.md) | Consolidação do E18 |
| [`docs/validacao/CONSOLIDACAO_VALIDACAO_EMPIRICA.md`](docs/validacao/CONSOLIDACAO_VALIDACAO_EMPIRICA.md) | Consolidação empírica E1–E18 |
| [`docs/ROADMAP_IMPLEMENTACAO_V1.md`](docs/ROADMAP_IMPLEMENTACAO_V1.md) | Fase 0.4.4: roadmap, reaproveitamento e fases da V1 |
| [`docs/DECISOES.md`](docs/DECISOES.md) | Decisões humanas e da fundação |
| [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) | Origem e classificação de componentes |
| [`AGENTS.md`](AGENTS.md) | Política always-on da fundação |

## Licença

A licença própria deste repositório **permanece pendente**. Ausência de `LICENSE` significa que ainda não há concessão publicada de uso.
