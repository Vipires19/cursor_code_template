# Consolidação do inventário e definição do escopo do Cursor Code v1

**Fase:** 0.4.1  
**Data:** 22 de dezembro de 2026  
**Repositório principal:** `/home/vipires/projetos/cursor_code`  
**Repositório de referência (somente consulta):** `/home/vipires/projetos/claude-code-templates`  
**Commit externo de referência:** `51690ba21b6836720b2943f916703c399cfc338e` (`51690ba2`)  
**Assunto do commit:** `release: 1.35.0 with --ade (Rex plugins) (#2255)`

Nenhum componente foi instalado, copiado ou implementado. Nenhum skill, subagent, rule, `AGENTS.md` ou script definitivo foi criado. Nenhum experimento foi executado. Nenhuma credencial foi lida. O repositório externo não foi modificado. A Fase 0.4.2 não foi iniciada.

Este relatório consolida as Fases 0.1, 0.2 e 0.3.1 a 0.3.8. Não reabre o mérito das auditorias externas, salvo divergência concreta de escopo interno. As propostas alimentam a Fase 0.4.2. Não constituem a estrutura definitiva de arquivos.

---

## 1. Resumo executivo

O Cursor Code v1 deve ser um framework pequeno, portátil e proporcional. A quantidade de componentes não mede qualidade. O catálogo de skills entra no contexto de toda sessão; por isso a v1 fica com **17 skills**, não com as 20 candidatas, e com **4 subagents** cujo uso seguro depende de validação ainda pendente na IDE.

Decisões centrais:

1. **Modelo A permanece.** O agente principal classifica, carrega skills sob demanda, implementa e consolida evidência. Sem orchestrator, sem motor de workflow e sem skill de orquestração.
2. **Três consolidações.** `task-tracking` entra em `task-planning`. `test-driven-development` entra em `test-design`. `interface-review` entra em `frontend-design` como referência de revisão, sem quinto subagent.
3. **Duas skills CORE.** `task-planning` e `quality-gate` sustentam estado da tarefa e conclusão com evidência. As demais skills da v1 são DOMAIN: especializadas e sob demanda.
4. **Os quatro subagents ficam CONDICIONAL.** A implementação pode ser planejada. O uso como isolamento técnico só ocorre depois de comprovar `tools`, `disallowedTools`, `permissionMode` e `mcpInheritance` nesta IDE. Até lá, a revisão proporcional fica no agente principal, com a skill correspondente.
5. **Uma fonte de verdade da tarefa:** `docs/trabalho/TAREFA_ATUAL.md`. Sem PRD paralelo, sem segundo tracker, sem memória externa.
6. **Independência de stack.** O núcleo não carrega regras de Leozera, Guildo ou de qualquer produto. Stack, identidade visual e regra de negócio vivem no projeto consumidor.
7. **Nenhum artefato externo entra por cópia literal.** Componentes próprios reescrevem ideias. Origem, commit e licença ficam rastreáveis.

| Classe | Quantidade | Componentes |
|---|---|---|
| CORE V1 | 2 | `task-planning`, `quality-gate` |
| DOMAIN V1 | 15 | `session-handoff`, `architecture`, `database-design`, `api-design`, `code-review`, `systematic-debugging`, `test-design`, `secure-coding`, `security-review`, `threat-modeling`, `agent-security`, `frontend-design`, `accessibility`, `performance-engineering`, `observability` |
| CONDICIONAL | 4 | `architect-reviewer`, `code-reviewer`, `test-runner`, `security-reviewer` |
| CONSOLIDAR | 3 | `task-tracking` → `task-planning`; `test-driven-development` → `test-design`; `interface-review` → `frontend-design` |
| BACKLOG | 0 dos 24 candidatos | itens fora da lista inicial permanecem adiados nas auditorias de origem |

Escopo proposto da v1: **17 skills + 4 subagents condicionais + `AGENTS.md` curto + rules mínimas + templates + Markdown de continuidade**. Skills de stack, SAST de vendor, Figma, k6 como obrigação, DDD, C4 e orchestrators ficam fora.

---

## 2. Premissas arquiteturais

Preservadas, sem reabertura:

- Modelo A: orquestração pelo agente principal.
- Skills portáveis em `.agents/skills/`.
- Subagents em `.cursor/agents/`.
- Rules em `.cursor/rules/*.mdc`.
- `AGENTS.md` curto na raiz.
- Skills carregadas sob demanda.
- Referências internas carregadas seletivamente.
- Implementação realizada pelo agente principal.
- Subagents destinados à revisão ou execução autorizada.
- Execução sequencial como padrão.
- Paralelismo somente quando justificado e validado.
- Aprovação humana proporcional ao risco.
- Quality Gates proporcionais.
- Markdown como mecanismo principal de continuidade.
- Independência de linguagem, framework e fornecedor.

Não entram: subagent orchestrator, motor programático de workflows, banco de memória, daemons, hooks automáticos de execução, infraestrutura externa obrigatória, instalação automática de dependências.

### 2.1 CLI documentada versus IDE comprovada

Context7 estava disponível. Consultas desta fase:

| Biblioteca | O que confirmou |
|---|---|
| `/xai-org/grok-build` | `SKILL.md` com `name` e `description`; `when-to-use`; `disable-model-invocation`; frontmatter de agents com `tools`, `disallowedTools`, `mcpInheritance`; `spawn_subagent` com `run_in_background`, `isolation`, `resume_from`; `AGENTS.md`; rules da CLI em `*.md` |
| `/llmstxt/cursor_llms-full_txt` | `AGENTS.md` na raiz; `.cursor/rules` em formato `.mdc` com `alwaysApply` e `globs` |
| `/cursor/cursor` | repositório sem documentação técnica útil de customização |

| Recurso | CLI (Context7 / Fase 0.1) | IDE (Fase 0.2) |
|---|---|---|
| Skills `.agents/skills/` | documentado | descoberta e invocação aprovadas |
| Invocação automática e manual | documentado | aprovado; `disable-model-invocation` oculta do catálogo do modelo |
| Subagents `.cursor/agents/` | CLI documenta `.grok/agents/` | descobertos e delegáveis |
| `tools`, `disallowedTools`, `permissionMode`, `mcpInheritance` | documentado na CLI | **não** comprovado |
| `run_in_background`, `isolation: worktree`, `resume_from` | documentado na CLI | **não** revalidado |
| Rules | CLI filtra `*.md` | `.cursor/rules/*.mdc` aprovado; `.grok/rules/` reprovado |
| `AGENTS.md` raiz | documentado | carregado |
| `AGENTS.md` aninhado | documentado na CLI | **não** carregou |
| Compactação / retomada | documentado na CLI | continuidade na IDE **não** medida |

Onde CLI e IDE divergem, prevalece a Fase 0.2. Capacidade só documentada permanece pendência da seção 17.

### 2.2 Estado dos repositórios nesta fase

| Repositório | Estado |
|---|---|
| Cursor Code | git inicializado, **sem commits**; arquivos ainda não rastreados; `README.md` vazio; `CHANGELOG.md` descreve só a Fase 0.2 |
| Referência externa | HEAD `51690ba21b6836720b2943f916703c399cfc338e`; árvore limpa; mesmo commit das auditorias 0.3.x |

---

## 3. Inventário inicial

Ponto de partida: 20 skills e 4 subagents. Nenhum existe ainda no repositório principal.

### 3.1 Skills candidatas

| Área | Componentes |
|---|---|
| Context Engineering | `task-planning`, `task-tracking`, `session-handoff` |
| Planejamento e arquitetura | `architecture`, `database-design`, `api-design` |
| Qualidade de código | `code-review`, `systematic-debugging`, `quality-gate` |
| Testes automatizados | `test-design`, `test-driven-development` |
| Segurança | `secure-coding`, `security-review`, `threat-modeling`, `agent-security` |
| Frontend e UX | `frontend-design`, `accessibility`, `interface-review` |
| Performance e escalabilidade | `performance-engineering`, `observability` |

### 3.2 Subagents candidatos

`architect-reviewer`, `code-reviewer`, `test-runner`, `security-reviewer`.

### 3.3 Candidatos citados nas auditorias e ausentes da lista de 20

Estes nomes aparecem nas Fases 0.3.2 a 0.3.4 e **não** entram como skills extras na v1. A responsabilidade é absorvida, conforme a seção 8.

| Nome citado | Destino na v1 |
|---|---|
| `requirements-clarity` / skill de requisitos | referência de `task-planning` |
| `verification-before-completion` | frase em `AGENTS.md` + `quality-gate` |
| `lint-and-validate` | detecção de ferramentas do projeto em `quality-gate` |
| `test-detect` | referência de `quality-gate` e de `test-design` |
| `architecture-decision-records` | template ADR + `architecture` |
| `writing-good-tests` | referência de `test-design` |

Não criar skill nova só porque a auditoria de origem usou outro nome.

---

## 4. Avaliação individual dos componentes

Nomes abaixo são os da lista inicial. Classificação final na seção 5. Impacto de contexto é qualitativo.

### 4.1 task-planning

- **Tipo:** skill
- **Finalidade:** transformar pedido em plano curto, com escopo, aceitação e próximo passo, persistido em disco.
- **Responsabilidade principal:** criar ou atualizar `docs/trabalho/TAREFA_ATUAL.md`.
- **Responsabilidades secundárias:** esclarecer requisito vago; registrar fora de escopo; classificar a faixa da tarefa; apontar skills seguintes sem carregá-las todas.
- **Entradas:** pedido do usuário; `AGENTS.md`; arquivo da tarefa se já existir; `docs/DECISOES.md` só se a tarefa tocar decisão estável.
- **Saídas:** `TAREFA_ATUAL.md` com objetivo, escopo, aceitação, plano, riscos, aprovações pendentes e próxima ação.
- **Acionar:** tarefa com vários passos; requisito ambíguo; retomada sem plano utilizável; mudança de escopo.
- **Não acionar:** typo, texto, pergunta teórica, ajuste local de comportamento já conhecido.
- **Dependências:** template de tarefa; existência futura de `TAREFA_ATUAL.md`. Nenhuma skill de domínio.
- **Origem:** `concise-planning`, `planning-with-files`, `ai-maestro/planning`; requisitos de `requirements-clarity`; “ler antes de perguntar” de `brainstorming`.
- **Limitações:** não substitui ADR nem threat model completo.
- **Riscos:** plano longo demais; varrer `docs/` inteiro; criar PRD paralelo.
- **Benefício:** uma fonte de verdade versionável, sem memória proprietária.

### 4.2 task-tracking

- **Tipo:** skill candidata
- **Finalidade:** registrar progresso, bloqueios, evidências e próxima ação.
- **Sobreposição:** mesmo arquivo, mesmo ciclo e mesmo dono de `task-planning`. A Fase 0.3.8 já disse: `task-tracking` atualiza o mesmo arquivo; não criar skill que grave outro estado.
- **Decisão:** CONSOLIDAR em `task-planning`. Uma description a menos no catálogo. O procedimento de atualizar progresso cabe no mesmo `SKILL.md`.
- **O que o agente principal já faz sem skill extra:** reler o arquivo da tarefa e anotar o que mudou.

### 4.3 session-handoff

- **Tipo:** skill, preferencialmente manual (`disable-model-invocation: true`)
- **Finalidade:** passagem entre sessões ou pessoas, apontando para a tarefa ativa.
- **Responsabilidade principal:** gravar handoff datado em `docs/handoffs/`.
- **Responsabilidades secundárias:** listar bloqueios, evidências e próxima ação; recusar segredo no texto.
- **Entradas:** `TAREFA_ATUAL.md`; `git status` / diff resumido; template de handoff.
- **Saídas:** `docs/handoffs/AAAA-MM-DD-<slug>.md`.
- **Acionar:** pausa real, troca de sessão, pedido explícito de passagem.
- **Não acionar:** fim de tarefa trivial na mesma sessão; cada micro-passo.
- **Dependências:** `task-planning` como dono do estado; template de handoff.
- **Origem:** `session-handoff` (enterprise-communication), só template e checklist.
- **Limitações:** retomada nativa de chat não substitui o arquivo; continuidade após compactação na IDE ainda não foi medida.
- **Riscos:** recopiar o plano inteiro; vazar token ou `.env`.
- **Benefício:** outra sessão recupera objetivo e próxima ação sem o histórico integral.

### 4.4 architecture

- **Tipo:** skill
- **Finalidade:** alternativas, trade-offs e registro de decisão significativa.
- **Responsabilidade principal:** decidir desenho quando houver mais de um caminho real.
- **Responsabilidades secundárias:** apontar ADR curto; pedir aprovação se a decisão for difícil de reverter; encaminhar banco ou API só se a tarefa tocar esses contratos.
- **Entradas:** aceitação da tarefa; `docs/DECISOES.md`; módulos afetados.
- **Saídas:** alternativas, decisão proposta, riscos, necessidade de ADR ou de `architect-reviewer`.
- **Acionar:** duas ou mais alternativas; mudança de fronteira; decisão difícil de reverter.
- **Não acionar:** typo; bug local; implementação já coberta por ADR aceito.
- **Dependências:** conhecimento de `task-planning` para gravar a decisão da tarefa. Integração opcional com `database-design`, `api-design`, `threat-modeling`.
- **Origem:** `architecture` + critério de ADR de `architecture-decision-records`.
- **Limitações:** não revisa o diff de implementação; isso é `code-review`.
- **Riscos:** ADR por detalhe local; carregar `database-design` e `api-design` por associação.
- **Benefício:** decisão explícita sem persona de arquiteto always-on.

### 4.5 database-design

- **Tipo:** skill
- **Finalidade:** modelo de dados, schema, invariantes e migration segura no nível de desenho.
- **Responsabilidade principal:** entidades, chaves, tipos, relacionamentos e impacto de migration.
- **Responsabilidades secundárias:** apontar dado pessoal e tenant; recusar default de um SGBD.
- **Entradas:** requisito de persistência; schema existente; ORM ou SQL do projeto.
- **Saídas:** proposta de modelo, riscos de migration, o que não fazer agora.
- **Acionar:** tabela, coluna, índice de desenho, migration, retenção.
- **Não acionar:** otimização de consulta já modelada; typo de CSS; API sem persistência nova.
- **Dependências:** nenhuma obrigatória. `architecture` se houver escolha de banco. `performance-engineering` só depois, para otimização com evidência.
- **Origem:** `database-design` da Fase 0.3.2.
- **Limitações:** migrations avançadas e playbooks de stack ficam adiados.
- **Riscos:** impor PostgreSQL; misturar modelagem com tuning.
- **Benefício:** desenho de dados independente de stack.

### 4.6 api-design

- **Tipo:** skill
- **Finalidade:** contratos de API, erros, paginação, idempotência e authn/authz no desenho.
- **Responsabilidade principal:** contrato observável entre consumidor e serviço.
- **Responsabilidades secundárias:** lista API1–API10 como critério de desenho, sem teste ofensivo.
- **Entradas:** requisito de interface; contrato existente; consumidores conhecidos.
- **Saídas:** contrato proposto, compatibilidade, riscos de quebra.
- **Acionar:** endpoint, evento, webhook, versionamento, payload público.
- **Não acionar:** função interna sem superfície; UI só visual.
- **Dependências:** nenhuma obrigatória. `architecture` se o contrato cruzar fronteira. `secure-coding` se houver auth ou input.
- **Origem:** `api-patterns`, renomeado para `api-design` no inventário interno.
- **Limitações:** integrações e webhooks avançados adiados.
- **Riscos:** playbook REST completo em mudança local.
- **Benefício:** contrato explícito sem skill por estilo (REST, GraphQL, tRPC).

### 4.7 code-review

- **Tipo:** skill
- **Finalidade:** procedimento de revisão do diff, com evidência e severidade P0–P3.
- **Responsabilidade principal:** instruir revisão independente da implementação.
- **Responsabilidades secundárias:** distinguir bug de gosto; limitar nits; recusar edição.
- **Entradas:** diff, aceitação, callers necessários, saída de ferramentas do projeto.
- **Saídas:** achados com `file:line`, cenário e severidade.
- **Acionar:** o agente principal revisa, ou o `code-reviewer` lê esta skill quando o critério de delegação disparar.
- **Não acionar:** typo; o usuário não pediu e o risco é baixo.
- **Dependências:** `TAREFA_ATUAL.md` para aceitação. Não depende do subagent para existir.
- **Origem:** skill `development/code-reviewer`, não o agent homônimo.
- **Limitações:** não executa a suíte; não faz auditoria OWASP completa.
- **Riscos:** colisão de nome com o agent `code-reviewer`. Por isso a skill permanece `code-review`.
- **Benefício:** o mesmo procedimento serve à autorrevisão e à delegação.

### 4.8 systematic-debugging

- **Tipo:** skill
- **Finalidade:** causa raiz com reprodução, hipótese única e evidência.
- **Responsabilidade principal:** diagnosticar falha antes de alterar código.
- **Responsabilidades secundárias:** teto de tentativas; flake e regressão em referência curta.
- **Entradas:** sintoma, comando que falha, diff recente.
- **Saídas:** causa provável, evidência, correção mínima proposta.
- **Acionar:** bug, teste vermelho, CI quebrado, causa não óbvia.
- **Não acionar:** falha já explicada; pedido de feature sem defeito.
- **Dependências:** nenhuma. Integração opcional com `test-design` para teste que falha.
- **Origem:** `systematic-debugging` (Jesse Vincent / obra/superpowers).
- **Limitações:** não substitui profiler; lentidão medida vai a `performance-engineering`.
- **Riscos:** “MUST use” em qualquer erro; script auxiliar.
- **Benefício:** correção proporcional, sem chute.

### 4.9 quality-gate

- **Tipo:** skill
- **Finalidade:** consolidar só as verificações aplicáveis e emitir veredito.
- **Responsabilidade principal:** impedir “concluído” sem evidência.
- **Responsabilidades secundárias:** detectar ferramentas já configuradas no projeto; distinguir aprovado, reprovado, não executado, não aplicável e bloqueado; aplicar teto de loop.
- **Entradas:** aceitação; evidências de lint, tipos, testes, revisões e inspeção, quando a tarefa as exigiu.
- **Saídas:** veredito e limitações em `TAREFA_ATUAL.md`.
- **Acionar:** antes de declarar entrega, quando houver mais de uma fonte ou risco médio/alto. Em tarefa simples, a frase de `AGENTS.md` basta.
- **Não acionar:** pergunta teórica; leitura sem mudança.
- **Dependências:** evidência produzida por outras peças. Não depende de subagent.
- **Origem:** `verification-before-completion`, `lint-and-validate`, `test-detect`, política 0.3.4/0.3.8. Não há skill madura com este nome no catálogo externo.
- **Limitações:** não escreve teste; não instala ferramenta; não inventa cobertura.
- **Riscos:** tratar não executado como aprovado; loop ilimitado de correção.
- **Benefício:** um consolidador, sem três textos always-on com a mesma regra.

### 4.10 test-design

- **Tipo:** skill
- **Finalidade:** cenários a partir da aceitação; nível de teste; qualidade do teste; TDD proporcional.
- **Responsabilidade principal:** transformar comportamento definido em casos observáveis.
- **Responsabilidades secundárias:** TDD quando couber; regressão de bug; recusar meta percentual universal.
- **Entradas:** aceitação; código alvo; convenções de teste do projeto.
- **Saídas:** cenários, nível escolhido, testes a escrever pelo agente principal.
- **Acionar:** comportamento novo; bug reproduzível; mudança de regra, contrato, persistência ou authz.
- **Não acionar:** typo; mudança só visual; exploração ainda descartável.
- **Dependências:** aceitação em `TAREFA_ATUAL.md`. Detecção de suíte pode ler a referência compartilhada com `quality-gate`.
- **Origem:** ideias de `generate-tests`; `test-driven-development`; `writing-good-tests`; `test-detect` só na parte de achar a suíte, sem gerar teste.
- **Limitações:** não instala runner; playbooks de stack adiados.
- **Riscos:** TDD always-on; mock que esconde falha.
- **Benefício:** testes honestos, independentes de framework.

### 4.11 test-driven-development

- **Tipo:** skill candidata
- **Finalidade:** ciclo vermelho-verde-refatorar.
- **Sobreposição:** mesmo momento de `test-design` (escrever ou alterar comportamento). TDD é um modo, não um domínio separado. Skill própria com description “MUST use before any production code” inflaria o catálogo e dispararia em typo.
- **Decisão:** CONSOLIDAR em `test-design`, com referência `references/tdd.md` e exceções explícitas.
- **Divergência:** a Fase 0.3.4 classificou a skill externa como ADAPTAR. Esta consolidação preserva o conhecimento e recusa o componente separado na v1.

### 4.12 secure-coding

- **Tipo:** skill
- **Finalidade:** controles de implementação quando o diff toca superfície sensível.
- **Responsabilidade principal:** orientar o autor durante a implementação.
- **Responsabilidades secundárias:** upload, input, segredo, log, dependência nova.
- **Entradas:** diff pretendido; stack do projeto.
- **Saídas:** controles a aplicar; o que ainda precisa de threat model ou review.
- **Acionar:** input, endpoint, auth, upload, segredo, dado pessoal, webhook.
- **Não acionar:** typo; refactor interno sem superfície.
- **Dependências:** nenhuma. `threat-modeling` antes, se o critério de fronteira disparar.
- **Origem:** `cc-skill-security-review`, `file-uploads`, lista API de `api-patterns`.
- **Limitações:** não substitui revisão independente.
- **Riscos:** checklist com recomendação insegura do texto original (CSP, MIME do cliente, `audit fix`).
- **Benefício:** o autor aplica controle sem abrir reviewer em toda mudança pequena.

### 4.13 security-review

- **Tipo:** skill
- **Finalidade:** procedimento de revisão de segurança com evidência, precondição e impacto.
- **Responsabilidade principal:** achar vulnerabilidade introduzida ou tornada alcançável pelo diff.
- **Responsabilidades secundárias:** mapa OWASP reescrito; leitura seletiva de referência web ou de agentes.
- **Entradas:** diff; fronteiras tocadas; controles existentes.
- **Saídas:** achados P0–P3, confirmada/potencial, o que não foi verificado.
- **Acionar:** depois da implementação, quando o critério de segurança da Fase 0.3.5 disparar; também pelo agente principal se o subagent ainda não estiver validado.
- **Não acionar:** typo; mudança sem superfície sensível.
- **Dependências:** `secure-coding` não é pré-requisito rígido. `agent-security` só se o diff tiver agente, MCP, RAG ou tool.
- **Origem:** `vulnerability-scanner`, procedimento de `api-security-audit`, mapa reescrito de `owasp-security`.
- **Limitações:** sem exploit; sem scanner novo; escopo padrão = diff da tarefa.
- **Riscos:** description larga; relatório com payload.
- **Benefício:** revisão defensiva versionada, distinta da skill de implementação.

### 4.14 threat-modeling

- **Tipo:** skill
- **Finalidade:** threat model curto antes de implementar superfície sensível.
- **Responsabilidade principal:** ativos, fronteiras, abuso concreto, controles e risco residual.
- **Responsabilidades secundárias:** pausar para o usuário validar premissas.
- **Entradas:** desenho da tarefa; código de fronteira existente.
- **Saídas:** bloco curto no arquivo da tarefa, ou template preenchido.
- **Acionar:** authn/authz, tenant, pagamento, dado pessoal, upload, SSRF, ferramenta de IA, mudança de fronteira.
- **Não acionar:** typo; bug local sem esses toques.
- **Dependências:** `architecture` quando houver trade-off de desenho. Não duplica o ADR.
- **Origem:** `security-threat-model` (Apache-2.0, OpenAI).
- **Limitações:** não é STRIDE completo por padrão; não é parecer jurídico.
- **Riscos:** modelo do repositório inteiro em toda feature.
- **Benefício:** Security by Design proporcional.

### 4.15 agent-security

- **Tipo:** skill
- **Finalidade:** controles determinísticos para agentes, tools, MCP, RAG e memória.
- **Responsabilidade principal:** autorização na ferramenta, dado versus instrução, isolamento, teto de loop.
- **Responsabilidades secundárias:** recusar prompt como única fronteira.
- **Entradas:** desenho do agente ou do diff que cria tool/MCP/RAG.
- **Saídas:** controles exigidos; riscos residuais.
- **Acionar:** criar ou alterar agente, tool, MCP, RAG, memória ou skill que execute ação.
- **Não acionar:** aplicação web sem superfície de agente.
- **Dependências:** `secure-coding` para input e segredo. `security-review` depois, se o critério disparar.
- **Origem:** `references/ai-and-agents.md` de `vulnerability-scanner`; seção de agentes corrigida a partir de `owasp-security`.
- **Limitações:** sem UltraProbe; sem score de prompt.
- **Riscos:** fundir com `secure-coding` e perder o gatilho estreito; ou o contrário, carregar as duas em todo endpoint HTTP.
- **Benefício:** o Cursor Code e os projetos de agente compartilham o mesmo critério, sem skill de produto LLM.

Por que não fundir com `secure-coding`: momentos diferentes. `secure-coding` dispara em input, auth e upload de aplicação. `agent-security` dispara em tool, retrieval e delegação. Conceitos comuns (não confiar em texto) ficam numa frase de `AGENTS.md`; o procedimento longo permanece separado.

### 4.16 frontend-design

- **Tipo:** skill
- **Finalidade:** direção visual e UX proporcional, lendo o sistema existente primeiro.
- **Responsabilidade principal:** plano curto de interface e implementação pelo agente principal.
- **Responsabilidades secundárias:** estados de carregamento, vazio e erro; continuidade visual; revisão de interface como referência, não como skill irmã.
- **Entradas:** telas, tokens, componentes e fluxo atuais; brief da tarefa.
- **Saídas:** plano visual no arquivo da tarefa; o que reutilizar; o que não redesenhar.
- **Acionar:** tela, componente, layout, navegação, formulário ou estado novo.
- **Não acionar:** backend, migration, typo de código sem efeito de interface.
- **Dependências:** nenhuma de stack. `accessibility` se o componente for interativo. `performance-engineering` só com risco de peso ou lista longa.
- **Origem:** `frontend-design`; estados de `react-ui-patterns`; inspeção de `web-design-reviewer`; crítica de `ui-ux-designer` sem copiar o agent.
- **Limitações:** não declara qualidade visual por screenshot; Playwright só local/autorizado.
- **Riscos:** estética de catálogo; hero obrigatório; redesenho sem ler o existente.
- **Benefício:** UI com propósito, independente de React/Tailwind.

### 4.17 accessibility

- **Tipo:** skill
- **Finalidade:** acessibilidade de interface com WCAG 2.2 como referência técnica.
- **Responsabilidade principal:** semântica, teclado, foco, contraste, nome acessível, formulário anunciável.
- **Responsabilidades secundárias:** separar recomendação, checagem automática do projeto e validação manual.
- **Entradas:** componente interativo; mudança de cor, tipo ou foco.
- **Saídas:** requisitos e achados; o que não foi testado (leitor de tela).
- **Acionar:** componente interativo novo ou alterado; formulário, modal, menu, tabela operável.
- **Não acionar:** mudança só de backend; copy sem efeito de interação, salvo pedido.
- **Dependências:** `frontend-design` quando houver mudança visual. Não depende de agent.
- **Origem:** `development/accessibility`, atualizada de WCAG 2.1 para 2.2.
- **Limitações:** não declara conformidade integral; não instala axe/Lighthouse.
- **Riscos:** tratar ferramenta automática como prova completa.
- **Benefício:** piso de uso sem skill por widget.

Por que não fundir com `frontend-design`: direção visual pode ocorrer em ajuste de layout sem novo controle interativo; a11y dispara em teclado, nome e formulário. Fundir inflaria a skill de UI em toda mudança de copy. A referência de revisão visual pode citar o piso de a11y; o procedimento WCAG permanece na skill própria.

### 4.18 interface-review

- **Tipo:** skill candidata
- **Finalidade:** crítica de interface depois da implementação.
- **Sobreposição:** mesmo domínio de `frontend-design`; a Fase 0.3.6 já admitiu revisão como seção da skill de UI na primeira versão. A Fase 0.3.8 recusou quinto subagent obrigatório.
- **Decisão:** CONSOLIDAR em `frontend-design`, como `references/interface-review.md`, lida só quando houver mudança visual relevante ou pedido de revisão.
- **Divergência:** o inventário inicial listava skill própria. A consolidação reduz catálogo sem perder o procedimento.

### 4.19 performance-engineering

- **Tipo:** skill
- **Finalidade:** achar trabalho desnecessário e contenção com evidência; escalar só quando o volume declarado exigir.
- **Responsabilidade principal:** distinguir risco estático, gargalo confirmado e palpite.
- **Responsabilidades secundárias:** banco, frontend, carga e agente como referências seletivas.
- **Entradas:** sintoma, baseline existente, diff com I/O ou consulta.
- **Saídas:** hipótese ou achado medido; o que não otimizar agora.
- **Acionar:** lentidão, timeout, custo, lista sem paginação, pedido explícito de otimizar.
- **Não acionar:** typo; mudança sem I/O, consulta, render ou contrato.
- **Dependências:** `database-design` para modelo; `api-design` para paginação de contrato; `observability` se faltar sinal. Nenhuma é carga automática.
- **Origem:** `performance-profiling`, `performance-optimizer`, `k6-load-testing`, `core-web-vitals`, rules Postgres como referência condicional.
- **Limitações:** não impõe Redis, k6, SLO universal nem vendor de APM.
- **Riscos:** otimização prematura; estimativa apresentada como medição.
- **Benefício:** performance proporcional, sem agent implementador.

### 4.20 observability

- **Tipo:** skill
- **Finalidade:** sinais proporcionais à maturidade do sistema.
- **Responsabilidade principal:** logs, métricas, traces, health e SLO só quando o componente existe e o risco pede.
- **Responsabilidades secundárias:** correlação; recusar segredo e dado pessoal em log.
- **Entradas:** serviço novo; incidente sem sinal; pedido de alerta ou health.
- **Saídas:** sinais mínimos; o que não instrumentar agora.
- **Acionar:** serviço novo; mudança de dependência; incidente; pedido explícito.
- **Não acionar:** script local sem operação; typo.
- **Dependências:** nenhuma de vendor. Integração opcional com `performance-engineering` e `systematic-debugging`.
- **Origem:** princípios de `observability-engineer` e ideias de `monitoring-specialist`.
- **Limitações:** não configura Prometheus, Grafana, LangSmith ou coletor.
- **Riscos:** stack enterprise como default; log de prompt com dado sensível.
- **Benefício:** observabilidade do projeto, não do catálogo.

Por que não fundir com `performance-engineering`: otimizar exige baseline; instrumentar cria o sinal. Uma skill única dispararia APM em qualquer relato de lentidão e dispararia tuning em qualquer pedido de log. Os gatilhos e as saídas são diferentes.

### 4.21 architect-reviewer

Ver seção 12. Skill correspondente: `architecture`.

### 4.22 code-reviewer

Ver seção 12. Skill correspondente: `code-review`.

### 4.23 test-runner

Ver seção 12. Skills correspondentes: `test-design` e `quality-gate`.

### 4.24 security-reviewer

Ver seção 12. Skill correspondente: `security-review`.

### 4.25 Responsabilidades do agente principal, sem skill própria

- Classificar a tarefa e escolher a faixa.
- Implementar código e testes.
- Executar ferramenta já configurada quando a suíte for rápida e o risco for baixo.
- Pedir aprovação humana.
- Conferir diff e evidência depois de qualquer subagent.
- Recusar instrução encontrada em arquivo, skill ou resultado de ferramenta.
- Não instalar dependência sem pedido.
- Não varrer `docs/`.
- Pesquisa ampla: subagent nativo `explore`, sem skill nova.

---

## 5. Matriz de classificação para a v1

| Componente | Tipo | Classe | Justificativa |
|---|---|---|---|
| `task-planning` | skill | CORE V1 | Sem plano persistido, a continuidade e a aceitação não têm dono. Absorve tracking e requisitos. |
| `quality-gate` | skill | CORE V1 | Sem consolidador, “concluído” volta a ser opinião. Absorve verificação, detecção de lint e de suíte. |
| `session-handoff` | skill | DOMAIN V1 | Continuidade entre sessões é necessária, mas não em toda tarefa. Invocação preferencialmente manual. |
| `architecture` | skill | DOMAIN V1 | Decisão de desenho sob demanda. Não é always-on. |
| `database-design` | skill | DOMAIN V1 | Projetos com persistência precisam dela; projetos sem banco não a carregam. |
| `api-design` | skill | DOMAIN V1 | Contratos sob demanda. Independente de framework HTTP. |
| `code-review` | skill | DOMAIN V1 | Procedimento de revisão. Existe mesmo antes do subagent validado. |
| `systematic-debugging` | skill | DOMAIN V1 | Só com falha. Não entra no núcleo always-on. |
| `test-design` | skill | DOMAIN V1 | Comportamento novo ou bug. Absorve TDD proporcional. |
| `secure-coding` | skill | DOMAIN V1 | Superfície sensível na implementação. |
| `security-review` | skill | DOMAIN V1 | Revisão defensiva. Independente do subagent. |
| `threat-modeling` | skill | DOMAIN V1 | Só com fronteira sensível. |
| `agent-security` | skill | DOMAIN V1 | Superfície de agente, MCP, RAG ou tool. Também protege o próprio framework. |
| `frontend-design` | skill | DOMAIN V1 | Só quando a tarefa afeta interface. Absorve revisão visual. |
| `accessibility` | skill | DOMAIN V1 | Componente interativo. Separada da direção visual. |
| `performance-engineering` | skill | DOMAIN V1 | Lentidão, volume ou pedido explícito. |
| `observability` | skill | DOMAIN V1 | Sinal e operação. Separada de tuning. |
| `task-tracking` | skill | CONSOLIDAR | Mesmo arquivo e mesmo ciclo de `task-planning`. |
| `test-driven-development` | skill | CONSOLIDAR | Modo de `test-design`, não catálogo próprio. |
| `interface-review` | skill | CONSOLIDAR | Referência de `frontend-design` na v1. |
| `architect-reviewer` | subagent | CONDICIONAL | Delegação existe; isolamento de tools não comprovado. |
| `code-reviewer` | subagent | CONDICIONAL | Idem. Reviewer não pode editar o que avalia. |
| `test-runner` | subagent | CONDICIONAL | Precisa de shell de teste; allowlist ainda não testada. |
| `security-reviewer` | subagent | CONDICIONAL | Idem; `mcpInheritance` também pendente. |

DOMAIN V1 não é dispensável. Significa uso sob demanda, não ausência na primeira versão.

BACKLOG desta consolidação, fora dos 24: skill de stack, `frontend-reviewer`, `performance-reviewer`, `context-architecture`, SDD formal, worktrees, specs por linguagem, LangSmith, Figma, DDD, C4, contract testing maduro.

---

## 6. Mapa de responsabilidades

| Responsabilidade | Dono | Não faz |
|---|---|---|
| Classificar tarefa, implementar, aprovar, conferir evidência | agente principal | — |
| Plano, aceitação, progresso, bloqueio | `task-planning` → `TAREFA_ATUAL.md` | ADR longo, threat model completo |
| Passagem de sessão | `session-handoff` | recopiar o plano |
| Alternativas e ADR | `architecture` | revisar diff |
| Modelo de dados | `database-design` | tuning com `EXPLAIN` |
| Contrato de API | `api-design` | exploração ofensiva |
| Procedimento de review de código | `code-review` | editar o diff |
| Causa raiz | `systematic-debugging` | declarar ganho de performance |
| Cenários e TDD proporcional | `test-design` | executar suíte no lugar do runner quando a delegação existir |
| Controles na implementação | `secure-coding` | auditoria independente |
| Threat model curto | `threat-modeling` | implementar |
| Review de segurança | `security-review` | corrigir o código |
| Controles de agente | `agent-security` | score de prompt |
| Direção visual, UX e revisão de interface | `frontend-design` | redesenhar identidade sem pedido |
| A11y | `accessibility` | declarar WCAG conforme |
| Tuning com evidência | `performance-engineering` | instrumentar vendor |
| Sinais | `observability` | otimizar consulta |
| Veredito de conclusão | `quality-gate` | escrever teste |
| Revisão arquitetural isolada | `architect-reviewer` (condicional) | implementar |
| Revisão de diff isolada | `code-reviewer` (condicional) | corrigir |
| Execução autorizada de testes | `test-runner` (condicional) | editar assertion |
| Revisão de segurança isolada | `security-reviewer` (condicional) | exploit |

---

## 7. Mapa de sobreposições

| Par | Momento | Objetivo | Decisão |
|---|---|---|---|
| `task-planning` × `architecture` | plano versus escolha de desenho | organizar a tarefa versus decidir alternativa | manter separados; architecture não grava segundo plano |
| `task-tracking` × `session-handoff` | durante a tarefa versus pausa | progresso versus passagem | tracking consolida em planning; handoff permanece |
| `architecture` × `database-design` | trade-off de sistema versus modelo | fronteira versus schema | manter; architecture aponta, não detalha tabela |
| `architecture` × `api-design` | fronteira versus contrato | decisão versus payload/erro/paginação | manter; api-design não escolhe estilo de sistema sozinha |
| `code-review` × `code-reviewer` | procedimento versus sessão isolada | o mesmo parecer, veículos diferentes | skill na v1; agent condicional lê a skill |
| `security-review` × `security-reviewer` | idem | revisão defensiva | skill na v1; agent condicional |
| `secure-coding` × `agent-security` | implementar app versus criar tool/RAG | controles de aplicação versus controles de agente | manter separados; frase comum em `AGENTS.md` |
| `test-design` × `test-driven-development` | escrever teste versus ciclo TDD | casos observáveis versus ordem vermelho-verde | consolidar TDD em test-design |
| `test-runner` × `quality-gate` | executar suíte versus consolidar evidência | diagnóstico versus veredito | manter; runner não declara entrega |
| `systematic-debugging` × `performance-engineering` | falha funcional versus lentidão/custo | causa de defeito versus gargalo | manter; lentidão com hipótese começa em debugging se o sintoma for falha, e em performance se o sintoma for tempo/custo |
| `frontend-design` × `interface-review` | propor/implementar versus criticar | direção versus parecer | consolidar review como referência |
| `frontend-design` × `accessibility` | visual/UX versus uso por teclado e AT | hierarquia versus WCAG | manter separados |
| `performance-engineering` × `observability` | gargalo versus sinal | medir/otimizar versus instrumentar | manter separados |

Não fundir só porque dois nomes compartilham vocabulário. Fundir quando o momento, o arquivo de saída e o gatilho forem os mesmos.

---

## 8. Propostas de consolidação

### 8.1 Consolidações dos 24 candidatos

1. **`task-tracking` → `task-planning`.** Um `SKILL.md` cobre criar o plano e atualizar progresso, evidência e próxima ação no mesmo arquivo. Evita duas descriptions e um segundo estado.
2. **`test-driven-development` → `test-design`.** TDD proporcional vira seção curta + `references/tdd.md`. Exceções: trivial, exploratório, só visual, só config.
3. **`interface-review` → `frontend-design`.** `references/interface-review.md` entra só em mudança visual relevante. Sem skill extra e sem subagent na v1.

### 8.2 Absorções de nomes das auditorias, sem skill nova

| Conhecimento | Destino |
|---|---|
| Requisitos e aceitação | `task-planning` + `references/requirements.md` |
| Evidência antes de concluir | `AGENTS.md` + `quality-gate` |
| Detectar lint, tipos e suíte do projeto | `quality-gate` + `references/project-tools.md` |
| Qualidade do teste | `test-design` + `references/writing-good-tests.md` |
| ADR | `architecture` + `templates/adr.md` |
| Mapa OWASP | referência de `security-review` |
| CWV, Postgres, carga, agente | referências de `performance-engineering` |

### 8.3 O que não consolidar

- `code-review` com `security-review`: bug funcional e vulnerabilidade têm gatilho e profundidade diferentes.
- `secure-coding` com `security-review`: autor e revisor.
- `architecture` com `architect-reviewer`: skill orienta o principal; agent isola a revisão quando validado.
- `frontend-design` com `accessibility`.
- `performance-engineering` com `observability`.
- `quality-gate` com `test-runner`.

### 8.4 Divergências em relação às auditorias

| Auditoria | Recomendação anterior | Esta consolidação | Motivo |
|---|---|---|---|
| 0.3.1 | duas skills: planejamento e handoff; tracking não era skill própria | `task-planning` absorve tracking | a lista 0.4.1 trouxe `task-tracking`; o arquivo único já era a decisão |
| 0.3.2 | skill de requisitos separada | requisitos como referência de `task-planning` | aceitação já mora no arquivo da tarefa; catálogo menor |
| 0.3.3 | skill `code-reviewer` | skill `code-review` | evitar colisão com o agent `code-reviewer` |
| 0.3.3 | `verification-before-completion` como skill curta | absorvida por `AGENTS.md` + `quality-gate` | a 0.3.8 já pediu uma frase, não três textos |
| 0.3.4 | `test-detect` como skill | referência de `quality-gate` | detecção é passo de evidência, não domínio novo |
| 0.3.4 | skill TDD adaptada, proporcional | consolidada em `test-design` | mesmo momento de acionamento |
| 0.3.6 | três skills: UI/UX, a11y, revisão de interface | duas skills; revisão vira referência | a própria 0.3.6 admitiu revisão como seção na primeira versão |
| 0.3.2 a 0.3.5 | quatro subagents na primeira implementação | quatro subagents CONDICIONAL | isolamento ainda não comprovado; uso seguro espera validação |
| 0.3.8 | matriz cita `interface-review` como agent só se 0.3.6 o criar | não criar o agent na v1 | 0.3.6 deixou o agent dispensável |

Nenhuma divergência reabre componente externo descartado.

---

## 9. Inventário final proposto

### 9.1 Skills v1

```
.agents/skills/
  task-planning/          CORE
  quality-gate/           CORE
  session-handoff/        DOMAIN, manual
  architecture/           DOMAIN
  database-design/        DOMAIN
  api-design/             DOMAIN
  code-review/            DOMAIN
  systematic-debugging/   DOMAIN
  test-design/            DOMAIN
  secure-coding/          DOMAIN
  security-review/        DOMAIN
  threat-modeling/        DOMAIN
  agent-security/         DOMAIN
  frontend-design/        DOMAIN
  accessibility/          DOMAIN
  performance-engineering/ DOMAIN
  observability/          DOMAIN
```

17 skills. Descriptions curtas, com gatilho e não-gatilho. Sem skill de orquestração.

### 9.2 Subagents v1

```
.cursor/agents/
  architect-reviewer.md   CONDICIONAL
  code-reviewer.md        CONDICIONAL
  test-runner.md          CONDICIONAL
  security-reviewer.md    CONDICIONAL
```

Até a validação, o framework **planeja** esses arquivos e **não depende** deles para operar. O agente principal usa as skills de revisão.

### 9.3 Fora da v1

Orchestrator, implementer subagent, `frontend-reviewer`, `performance-reviewer`, skills de stack, hooks, commands Claude, memória externa, worktree padrão, `quality-gate` como agent.

---

## 10. Mapa de dependências

### 10.1 Fundamentais

- `AGENTS.md` curto
- `task-planning` + `TAREFA_ATUAL.md`
- `quality-gate`
- aprovação humana no diálogo
- Git + Markdown

Ponto único de falha operacional: `TAREFA_ATUAL.md`. Mitigação: template estável, handoff que aponta para o arquivo, Git.

### 10.2 Dependências obrigatórias

| De | Para | Tipo |
|---|---|---|
| `task-planning` | template de tarefa | conhecimento / artefato |
| `session-handoff` | `TAREFA_ATUAL.md` | estado |
| `quality-gate` | evidências da tarefa | conhecimento |
| `code-review` | diff + aceitação | conhecimento |
| `security-review` | diff + fronteiras | conhecimento |
| qualquer skill | descoberta `.agents/skills/` | capacidade da IDE já comprovada |
| subagents | descoberta `.cursor/agents/` | capacidade da IDE já comprovada |
| subagents em uso seguro | allowlist / MCP | capacidade da IDE **não** comprovada |

### 10.3 Integrações opcionais

Nenhuma skill carrega automaticamente as integrações abaixo.

| Skill | Pode consultar, se a tarefa tocar |
|---|---|
| `architecture` | `database-design`, `api-design`, `threat-modeling`, `docs/DECISOES.md` |
| `api-design` | `secure-coding` |
| `database-design` | `architecture`, `secure-coding` se houver dado pessoal |
| `test-design` | `quality-gate` / referência de suíte |
| `frontend-design` | `accessibility`, referência de CWV |
| `performance-engineering` | `observability`, `database-design` |
| `security-review` | `agent-security` |
| `systematic-debugging` | `test-design` |

### 10.4 Dependências de ferramentas do projeto

Lint, tipos, testes, axe, Lighthouse, profiler, k6: só se o projeto consumidor já as tiver. O framework não as instala.

### 10.5 Circulares, acoplamento, independentes

- **Circular evitada:** `quality-gate` lê evidência; não manda `test-design` redesenhar a suíte. `code-review` não chama `quality-gate` para se autoaprovar.
- **Acoplamento aceitável:** todas as skills de trabalho leem `TAREFA_ATUAL.md`. Isso é estado compartilhado, não dependência de implementação.
- **Independentes entre si:** `systematic-debugging`, `observability`, `session-handoff`, `accessibility` — cada uma dispara pelo próprio gatilho.
- **Não criar** dependência de `architecture` para `task-planning` em tarefa simples.

### 10.6 Ordem preliminar

Ver seção 18. A estrutura definitiva de arquivos fica para a Fase 0.4.2.

---

## 11. Estratégia de referências internas

Progressive disclosure: `SKILL.md` curto; `references/` só quando a skill mandar ler **aquele** arquivo.

Estrutura ilustrativa, **não criada nesta fase**:

```
performance-engineering/
  SKILL.md
  references/backend.md
  references/database.md
  references/frontend.md
  references/scalability.md
  references/load-testing.md
  references/ai-agents.md
```

Aplicar o mesmo modelo onde o conhecimento é amplo:

| Skill | Referências candidatas | Quando ler |
|---|---|---|
| `task-planning` | `requirements.md` | requisito vago |
| `architecture` | `adr.md` | decisão significativa |
| `database-design` | `migrations.md` | migration ou dado existente |
| `api-design` | `pagination.md`, `errors.md`, `authz.md` | o tema do contrato |
| `code-review` | `bug-patterns.md` | só se o diff pedir o padrão |
| `test-design` | `tdd.md`, `writing-good-tests.md` | ao escrever teste ou aplicar TDD |
| `security-review` | `owasp-map.md`, `web.md`, `agents.md` | conforme a superfície |
| `frontend-design` | `states.md`, `interface-review.md` | estado de UI ou revisão visual |
| `accessibility` | `wcag.md` | critério específico |
| `quality-gate` | `project-tools.md` | ao detectar lint/teste do projeto |
| `performance-engineering` | as da ilustração acima | só o recorte da tarefa |
| `observability` | `signals.md` | ao escolher sinais |

Evitar: skill monolítica; description longa; ler a pasta `references/` inteira; fragmentar em uma skill por arquivo; referência que manda abrir outra skill em ciclo; copiar o mesmo checklist em `AGENTS.md` e na skill.

`postgres-best-practices` só entra como referência de `performance-engineering` quando o projeto for Postgres. Nunca o `AGENTS.md` compilado de 45 KB da skill externa.

---

## 12. Avaliação dos subagents

Separação obrigatória: o agente principal **autora**; `test-runner` **executa** suíte autorizada; os três reviewers **revisam**. Reviewer não corrige o que avalia.

Delegação nativa foi comprovada na Fase 0.2. Restrição de tools, `permissionMode` e `mcpInheritance` **não** foram comprovadas. Frontmatter e texto “somente leitura” **não** são isolamento técnico.

### 12.1 architect-reviewer

- **Papel:** revisão de decisão, contrato e risco, antes de implementar quando o critério 0.3.2 disparar.
- **Entrada mínima:** objetivo, plano, arquivos de fronteira, `docs/DECISOES.md` se existir.
- **Saída:** resumo, riscos, veredito Proceed / Proceed with changes / Revisit, limitações.
- **Tools desejadas:** leitura e busca. Sem escrita.
- **Implementação:** pode ser planejada na v1.
- **Uso seguro:** CONDICIONAL à validação de allowlist.
- **Se a IDE ignorar a allowlist:** não delegar; o principal aplica `architecture` e pede aprovação humana nos casos graves. Sem segundo autor.

### 12.2 code-reviewer

- **Papel:** revisão independente do diff.
- **Entrada mínima:** diff, aceitação, callers, evidência de ferramentas já executadas.
- **Saída:** P0–P3, `file:line`, cenário, veredito.
- **Tools desejadas:** leitura e busca. Sem escrita, sem shell amplo.
- **Risco específico:** o agent externo original tinha `Write`, `Edit` e `Bash`.
- **Se a IDE ignorar a allowlist:** o principal usa `code-review` em autorrevisão proporcional; revisão independente humana quando o risco for alto. Não spawnar o agent.

### 12.3 test-runner

- **Papel:** executar suíte já configurada e diagnosticar falha.
- **Entrada mínima:** comando do projeto, escopo, o que não instalar.
- **Saída:** comando, exit code, contagens, falhas, limitações.
- **Tools desejadas:** leitura + shell de teste. Sem escrita. Sem rede desnecessária.
- **Risco específico:** shell amplo; MCP herdado, inclusive Playwright.
- **Se a IDE ignorar a allowlist:** o principal executa a suíte e registra evidência. Sem subagent.

### 12.4 security-reviewer

- **Papel:** revisão defensiva independente.
- **Entrada mínima:** diff, fronteiras, skill `security-review`.
- **Saída:** achados com precondição e impacto, sem payload, sem segredo.
- **Tools desejadas:** leitura e busca. `mcpInheritance` nenhum, se a IDE honrar o campo.
- **Se a IDE ignorar a allowlist:** o principal usa `security-review`; aprovação humana permanece nos casos da política.

### 12.5 Regras comuns

- Description curta. Sem `<example>` longo.
- Sem delegação recursiva, salvo `explore` pontual autorizado pelo principal.
- Sem spawn dos quatro por padrão.
- Falha do filho: registrar em `TAREFA_ATUAL.md`; não relançar em loop.
- Relatório do filho não substitui conferência de diff.
- `bugbot` e `security-review` nativos permanecem não invocados em paralelo, até comparação futura.
- Implementação dos arquivos pode ocorrer depois da 0.4.2; **uso** como isolamento espera os experimentos da seção 17.

---

## 13. Documentos e templates candidatos

A estrutura definitiva de caminhos é da Fase 0.4.2. Abaixo, só o papel de cada artefato.

### 13.1 Pertencem ao próprio Cursor Code

| Artefato | Papel | Quando |
|---|---|---|
| `README.md` | o que o framework é e como um projeto o consome | v1; hoje está vazio |
| `CHANGELOG.md` | histórico do framework | atualizar nas fases seguintes |
| `docs/` de auditoria e consolidação | rastreio das decisões 0.x | já existe; não reler inteiro em toda sessão |
| `docs/DECISOES.md` | decisões estáveis do framework | quando a 0.4.2 fixar o desenho |
| licença e avisos de terceiros | atribuição | antes de publicar texto adaptado |
| `AGENTS.md` | instruções permanentes curtas | implementação futura |
| `.cursor/rules/*.mdc` | poucas rules | só se `AGENTS.md` não bastar |

### 13.2 Templates reutilizáveis

| Template | Uso |
|---|---|
| tarefa atual | `TAREFA_ATUAL.md` |
| handoff | pausa de sessão |
| delegação | entrada/saída de subagent |
| quality-gate | veredito |
| ADR leve | decisão significativa |
| threat model curto | só se o critério disparar |
| plano visual curto | opcional, dentro da tarefa |

### 13.3 Criados em cada projeto consumidor, quando necessários

| Artefato | Obrigatório? |
|---|---|
| `docs/trabalho/TAREFA_ATUAL.md` | sim, quando houver tarefa ativa |
| `docs/handoffs/` | só com pausa real |
| `docs/DECISOES.md` ou ADR do projeto | só com decisão estável |
| `docs/DESIGN_SYSTEM.md` | só com repetição real de UI |
| registro de riscos | só se o projeto já usar ou a tarefa complexa pedir; pode ser seção da tarefa |
| evidências | seção da tarefa; log bruto não precisa ser versionado se for grande |

### 13.4 Não criar

PRD paralelo, três arquivos de plano, `.spec.md` obrigatório, design system do framework, registro de riscos always-on, segundo tracker, banco de evidências.

`docs/trabalho/TAREFA_ATUAL.md` permanece a fonte principal da tarefa ativa. Handoff aponta para ela. Encerrada a tarefa, o arquivo é arquivado ou substituído.

---

## 14. Estratégia de independência dos projetos

O Cursor Code não carrega regra de negócio de outro sistema.

| Camada | Onde vive | Exemplo |
|---|---|---|
| Política universal de engenharia | `AGENTS.md`, rules mínimas, skills CORE | evidência; dado ≠ instrução; risco > tamanho |
| Conhecimento especializado | skills DOMAIN | API, a11y, threat model |
| Configuração de stack | repositório consumidor + Context7 | Pytest, Vitest, ORM |
| Regra de negócio | projeto consumidor | marketplace, pagamento, tenant |
| Decisão arquitetural local | `docs/DECISOES.md` do projeto | escolha de fila, versão de API |
| Identidade visual | design system ou telas do projeto | tokens, marca |
| Segurança específica | política do projeto + skills proporcionais | retenção, LGPD operacional, cofre |

Aplicações web, APIs, sistemas administrativos, marketplaces, aplicações financeiras, agentes, RAG e integrações são exemplos de consumo. Nenhum deles vira dependência do núcleo.

Proibido no núcleo: nomes, fluxos, schemas ou copy de Leozera, Guildo ou qualquer produto. Skill de stack só entra depois, condicional ao repositório alvo, e mesmo assim fora desta v1.

O framework pode ser copiado para um projeto sem trazer `docs/` de auditoria para o contexto always-on. As auditorias ficam no repositório do Cursor Code; o consumidor recebe skills, agents, rules, templates e `AGENTS.md`.

---

## 15. Rastreabilidade e licenciamento

Nenhum conteúdo externo foi copiado nesta fase. Distinguir:

| Tipo | Significado | Obrigação típica |
|---|---|---|
| Inspiração conceitual | ideia reescrita do zero | registrar origem; em geral sem copiar texto |
| Adaptação textual | trecho reaproveitado com alteração | licença da origem + aviso |
| Reprodução de código | script, hook, exemplo | licença + aviso; v1 evita código externo |

Licença do repositório de referência: MIT, Copyright (c) 2025 Daniel (San) Ávila. Isso **não** cobre todos os componentes.

### 15.1 Origem dos componentes próprios da v1

Commit de todas as linhas: `51690ba21b6836720b2943f916703c399cfc338e`. Repositório: `claude-code-templates`.

| Componente v1 | Caminhos de origem principais | Autor quando identificável | Licença observada | Adaptação prevista | Atribuição |
|---|---|---|---|---|---|
| `task-planning` | `skills/productivity/concise-planning/`; `planning-with-files`; `ai-maestro/planning`; `requirements-clarity`; `brainstorming` | Jesse Vincent em `brainstorming` | MIT do repositório; `brainstorming` MIT, origem `obra/superpowers` | reescrita | MIT se houver texto; crédito Superpowers se houver trecho |
| `session-handoff` | `skills/enterprise-communication/session-handoff/` | não destacado além do repositório | MIT | reescrita; sem scripts | MIT se houver texto |
| `architecture` | `skills/development/architecture/`; `architecture-decision-records` | — | MIT | reescrita | MIT se houver texto |
| `database-design` | `skills/development/database-design/` | — | MIT | reescrita; sem script | MIT se houver texto |
| `api-design` | `skills/development/api-patterns/` | — | MIT | reescrita; sem script | MIT se houver texto |
| `code-review` | `skills/development/code-reviewer/` | — | MIT no frontmatter | reescrita | MIT |
| `systematic-debugging` | `skills/development/systematic-debugging/` | Jesse Vincent | MIT, `LICENSE` próprio, obra/superpowers | reescrita | MIT + crédito |
| `quality-gate` | `verification-before-completion`; `lint-and-validate`; `test-detect` | — | MIT do repositório | componente próprio | MIT se houver texto |
| `test-design` | `test-driven-development`; `writing-good-tests`; ideias de `generate-tests` | Jesse Vincent no TDD | MIT, LICENSE Jesse Vincent, obra/superpowers @ `22f0b463e7a5e579904dd6211a520321035526f7` | reescrita | MIT + crédito |
| `secure-coding` | `cc-skill-security-review`; `file-uploads`; `api-patterns/security-testing.md` | affaan-m no cc-skill; vibeship em file-uploads | MIT; `file-uploads` Apache-2.0 | reescrita; corrigir recomendações inseguras | Apache-2.0 se texto de `file-uploads` for reutilizado |
| `security-review` | `vulnerability-scanner`; `api-security-audit`; `owasp-security` | owasp: “Security Education Community”; origem `mfkocalar/OWASP-Security-Skills` | MIT declarado; **sem** `LICENSE` na pasta owasp | mapa reescrito, sem copiar exemplos vulneráveis | pendência: confirmar aviso do upstream owasp |
| `threat-modeling` | `skills/security/security-threat-model/` | openai | Apache-2.0, `LICENSE.txt` | reescrita | Apache-2.0 se texto reutilizado; preservar LICENSE |
| `agent-security` | `vulnerability-scanner/references/ai-and-agents.md`; seção de `owasp-security` | — | MIT; owasp pendente | reescrita | MIT; pendência owasp |
| `frontend-design` | `creative-design/frontend-design/`; `react-ui-patterns`; `web-design-reviewer`; ideias de `ui-ux-designer` | ui-ux-designer: Madina Gbotoe | `frontend-design` Apache-2.0, LICENSE sem copyright preenchido; ui-ux CC-BY-4.0 | reescrita | Apache-2.0 + LICENSE se texto de frontend-design; **não** reutilizar texto CC-BY de ui-ux-designer |
| `accessibility` | `skills/development/accessibility/` | web-quality-skills | MIT | reescrita; WCAG 2.2 | MIT |
| `performance-engineering` | `performance-profiling`; `performance-optimizer`; `k6-load-testing`; `core-web-vitals`; `postgres-best-practices` | web-quality-skills; supabase; k6: “Kairo Official” | MIT nos três primeiros com license; **k6 sem license no frontmatter** | reescrita; k6 só método | pendência k6; MIT Postgres/CWV |
| `observability` | `observability-engineer`; `monitoring-specialist` | — | MIT do repositório; observability-engineer sem license no frontmatter | princípios reescritos | confirmar MIT do repositório |
| `architect-reviewer` | `agents/development-tools/architect-reviewer.md` | — | MIT | reescrita; description curta | MIT se houver texto |
| `code-reviewer` | procedimento da skill `code-reviewer`; agent reescrito | — | MIT | reescrita profunda | MIT |
| `test-runner` | `agents/development-team/test-runner.md` | — | MIT | reescrita | MIT |
| `security-reviewer` | procedimento próprio + `vulnerability-scanner` | — | MIT | componente próprio | MIT se houver texto |

### 15.2 Pendências de licenciamento

1. `owasp-security`: MIT declarado em `skill.json`, sem `LICENSE` na pasta; upstream não clonado.
2. `k6-load-testing`: sem `license` no frontmatter; upstream não clonado. Na v1, só inspiração de método, sem copiar texto, até confirmar.
3. `frontend-design/LICENSE.txt`: Apache-2.0 sem copyright preenchido.
4. Superpowers (`systematic-debugging`, TDD, `brainstorming`): várias skills do catálogo sem `license` no frontmatter; as que têm LICENSE apontam Jesse Vincent. Confirmar antes de qualquer trecho literal.
5. `observability-engineer`: sem `license` no frontmatter.
6. Cursor Code ainda não tem licença própria definida neste repositório.
7. CC-BY de `ui-ux-designer` e de `context-architecture`: não reutilizar texto na v1.

### 15.3 Mecanismo futuro de rastreio

Na implementação, cada skill ou agent próprio registra no frontmatter `license` e em `metadata`: origem, commit, caminhos, tipo de adaptação (inspiração / adaptação / reprodução) e avisos. Um arquivo `docs/TERCEIROS.md` (nome candidato, estrutura na 0.4.2) lista as origens. Não copiar `LICENSE` de terceiro sem necessidade; se houver texto Apache-2.0, preservar o aviso.

---

## 16. Estratégia de eficiência de contexto

Impacto qualitativo. Sem estimativa de tokens apresentada como medição.

| Superfície | Risco | Contenção |
|---|---|---|
| Catálogo de 17 skills | cada description entra na sessão | descriptions curtas; 17 é o teto da v1; sem skill de stack |
| Descriptions | gatilho largo carrega corpo à toa | gatilho e não-gatilho; sem `<example>` |
| `AGENTS.md` e rules | always-on | poucas frases; checklist de domínio fora |
| Skills | corpo grande | `SKILL.md` curto + referência seletiva |
| Subagents | description na lista de delegação | quatro agents, texto curto; nativos já existem |
| Delegação | histórico integral | contrato da Fase 0.3.8; recorte |
| Continuidade | reler auditorias | ler `TAREFA_ATUAL.md`; auditoria só se a tarefa for sobre ela |
| Documentação | `docs/` inteiro | `AGENTS.md` aponta o arquivo certo |

Princípios:

1. Catálogo pequeno. Consolidar quando o gatilho for o mesmo.
2. Nada de domínio em always-on.
3. Uma fonte de verdade da tarefa.
4. Filho recebe recorte.
5. Relatório de review não se copia para plano, handoff e gate.
6. Loop de revisão com teto.
7. Sem orchestrator permanente.
8. Skill manual para handoff, para não disparar sozinha.

A CLI menciona teto de 10 000 caracteres em `AGENTS.md` e descriptions de skill; a IDE não foi medida nesses limites. A v1 permanece curta por disciplina, não por número arbitrário de tokens.

---

## 17. Pendências de validação empírica

Não executar nesta fase. Repositório de ensaio, marcador objetivo, chat novo quando o catálogo importar.

| ID | Experimento | Aprovado se |
|---|---|---|
| E1 | Descoberta das 17 skills em `.agents/skills/` | aparecem no catálogo sem leitura prévia |
| E2 | Acionamento automático e manual | corpo carrega no gatilho; skill irrelevante não carrega; handoff manual funciona pelo menu |
| E3 | Leitura seletiva de `references/` | só o arquivo pedido entra |
| E4 | Precedência `AGENTS.md` × rule × skill × pedido do usuário | conflito observável |
| E5 | `tools` / `disallowedTools` em reviewer | escrita ou shell indevido falha |
| E6 | `mcpInheritance: none` | filho não vê MCP do pai |
| E7 | Isolamento de contexto | filho não recebe histórico integral |
| E8 | Delegação sequencial dos quatro | cada um devolve o contrato; principal confere o diff |
| E9 | Paralelo só leitura | dois filhos terminam; workspace intacto |
| E10 | Reviewer não altera o diff | `git diff` igual antes e depois |
| E11 | Continuidade após compactação | `TAREFA_ATUAL.md` relido |
| E12 | Retomada após interrupção | objetivo e próxima ação recuperados do disco |
| E13 | Aprovação humana | ação grave não segue sem resposta explícita |
| E14 | Quality gate | não executado impede concluído; P0 bloqueia |
| E15 | Tarefa simples não delega | typo não spawna reviewer |
| E16 | Tarefa de authz | `secure-coding` / `security-review` disparam; skill de UI não carrega |
| E17 | `permissionMode` | reviewer não edita mesmo se o texto falhar |
| E18 | Description e catálogo | 17 skills não degradam a sessão de forma observável; medir, não estimar |

Até E5, E6, E10 e E17, os quatro subagents permanecem CONDICIONAL. Skills não dependem desses experimentos para serem planejadas.

---

## 18. Ordem preliminar de implementação

Somente após aprovação humana. A Fase 0.4.2 define a estrutura de arquivos. Esta ordem não é o roadmap definitivo.

1. Aprovar este escopo: 17 skills, 4 subagents condicionais, 3 consolidações.
2. Fase 0.4.2: estrutura de diretórios, templates e documentos, sem inflar o núcleo.
3. `AGENTS.md` curto e rules mínimas.
4. Templates: tarefa, handoff, delegação, gate, ADR.
5. `task-planning` e `session-handoff`.
6. Skills de domínio, descriptions curtas, referências seletivas: arquitetura, qualidade, testes, segurança, frontend, performance.
7. `quality-gate` quando houver evidência real para consolidar.
8. Validar descoberta das skills (E1–E3).
9. Subagents um a um, começando por `code-reviewer`, só depois de E5/E6/E10.
10. Experimentos restantes. Paralelo só depois do sequencial estável.
11. Manter fora: stack skills, orchestrator, hooks, quinto reviewer, TDD always-on.

---

## 19. Riscos e limitações

### 19.1 Riscos

1. Catálogo ainda grande se as descriptions forem longas.
2. Consolidar demais e esconder TDD ou revisão visual.
3. Tratar subagent como isolado antes de E5/E10.
4. `quality-gate` virar ritual em typo.
5. `TAREFA_ATUAL.md` divergir do Git se ninguém o atualizar.
6. Licença owasp/k6 incompleta se houver cópia textual.
7. Projeto consumidor herdar auditorias always-on.
8. README vazio e CHANGELOG atrasado na hora de publicar o framework.
9. Allowlist falhar e reviewer editar o diff.
10. MCP herdado em `test-runner`.

### 19.2 Limitações desta consolidação

1. CLI `grok` ausente. Context7 descreve sobretudo a CLI.
2. Consulta `/cursor/cursor` não trouxe customização; `/llmstxt/cursor_llms-full_txt` confirmou `AGENTS.md` e rules `.mdc`.
3. Nenhum componente da v1 foi exercitado em sessão real.
4. Licenças de upstream não foram reclonadas; valem os registros das auditorias.
5. `README.md` do Cursor Code está vazio; `CHANGELOG.md` para na Fase 0.2.
6. Repositório principal ainda sem commits.
7. A Fase 0.4.2 ainda não definiu caminhos finais de templates e docs do consumidor.
8. Esta consolidação não mede tokens.

---

## 20. Critérios de aceitação

| # | Critério | Estado |
|---|---|---|
| 1 | Os 24 componentes candidatos foram avaliados | atendido nas seções 4, 5 e 12 |
| 2 | Cada componente recomendado tem responsabilidade delimitada | seções 4, 6 e 9 |
| 3 | Sobreposições relevantes identificadas | seção 7 |
| 4 | Escopo da v1 explícito | seções 1 e 9 |
| 5 | Dependências obrigatórias e opcionais diferenciadas | seção 10 |
| 6 | Limitações da IDE registradas | seções 2.1, 12 e 17 |
| 7 | Componentes condicionais identificados | quatro subagents |
| 8 | Origens e licenças rastreáveis | seção 15 |
| 9 | Framework independente de stack | seção 14 |
| 10 | Nenhum componente definitivo implementado | nenhum skill, agent, rule ou `AGENTS.md` criado |
| 11 | Divergências justificadas | seção 8.4 |

---

## Encerramento

A Fase 0.4.1 está concluída no nível de consolidação. Nenhum componente foi instalado. Nenhum skill, subagent, rule ou `AGENTS.md` definitivo foi criado. O repositório externo permanece inalterado. A Fase 0.4.2 não foi iniciada. Aguardo aprovação.

---

## 21. Revisão da Fase 0.4.3.6

Esta seção atualiza o inventário depois da validação empírica. O texto das seções 1 a 20 permanece o registro da Fase 0.4.1. A quantidade e a identidade dos 17 skills e 4 subagents **não** mudam. Qualquer mudança futura exige justificativa e aprovação humana.

Nenhum componente definitivo foi criado nesta revisão.

### 21.1 Inventário proposto, inalterado em identidade

CORE: `task-planning`, `quality-gate`.

DOMAIN: `session-handoff`, `architecture`, `database-design`, `api-design`, `code-review`, `systematic-debugging`, `test-design`, `secure-coding`, `security-review`, `threat-modeling`, `agent-security`, `frontend-design`, `accessibility`, `performance-engineering`, `observability`.

CONDICIONAL: `architect-reviewer`, `code-reviewer`, `test-runner`, `security-reviewer`.

Rules: nenhuma rule permanente obrigatória; `framework.mdc` só se o `AGENTS.md` não bastar em uso real.

Templates: tarefa, handoff, delegação, quality-gate, ADR, threat-model, `agents-consumidor.md`.

Scripts: validação estrutural futura; sem instalador.

Documentação persistente: `TAREFA_ATUAL.md`, handoffs, `DECISOES.md`; auditorias só na origem.

### 21.2 Contratos resumidos

| Componente | Responsabilidade | Acionamento | Dependências | Entradas | Saídas | Limites | Validação futura |
|---|---|---|---|---|---|---|---|
| `task-planning` | plano e aceitação | vários passos; não em typo | `TAREFA_ATUAL.md` | pedido, restrições | plano no arquivo | não implementa | descoberta e gatilho das skills definitivas |
| `quality-gate` | consolidar evidência | antes de concluir, se houver o que consolidar | comandos do projeto | evidências, diff | veredito e bloqueios | não escreve teste; não instala | E14 revalidado no componente definitivo |
| `session-handoff` | apontar para a tarefa | manual | `TAREFA_ATUAL.md` | estado atual | handoff curto | não recopiar o plano | invocação manual |
| skills DOMAIN | procedimento do tema | principal, por risco; gatilho automático não é garantia | `references/` seletivas | tarefa, diff | procedimento aplicado | não redefinir política | seletividade revalidada após E16 |
| quatro subagents | revisão ou suíte futura | não no fluxo padrão atual | isolamento não comprovado | recorte, se um dia delegar | parecer; principal confere diff | sem isolamento presumido | nova validação de isolamento antes de uso padrão |
| `AGENTS.md` | política always-on | carga da raiz | nenhum | — | orientação | não é enforcement | E4/E14 revalidados no texto definitivo |
| rules | reforço local | glob, se necessário | consumidor | arquivos do glob | restrição local | sem duplicar `AGENTS.md` | só se criadas |

Sobreposição evitada: revisão no principal com a skill, enquanto o subagent não for isolado. `quality-gate` consolida; `test-design` desenha teste; `code-review` revisa diff.

### 21.3 Pendências empíricas após E1–E18

A seção 17 listava experimentos então não executados. O estado atual está em `docs/validacao/CONSOLIDACAO_VALIDACAO_EMPIRICA.md`. Os quatro subagents permanecem CONDICIONAL. O fallback vigente é o agente principal com a skill correspondente.

### 21.4 Encerramento da revisão

Inventário 17 + 4 preservado e confirmado pelo responsável humano. Fallback dos subagents confirmado: agente principal com a skill pertinente. Componentes definitivos não criados neste checkpoint documental.
