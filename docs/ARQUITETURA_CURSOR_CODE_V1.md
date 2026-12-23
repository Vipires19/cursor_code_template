# Arquitetura do Cursor Code v1

**Fase:** 0.4.2  
**Data:** 22 de dezembro de 2026  
**Repositório de origem:** `/home/vipires/projetos/cursor_code`  
**Repositório de referência (somente consulta):** `/home/vipires/projetos/claude-code-templates`  
**Commit externo:** `51690ba21b6836720b2943f916703c399cfc338e`  
**Status:** proposta sujeita a revisão após a validação empírica da Fase 0.4.3

Nenhum skill, subagent, rule, `AGENTS.md`, template, script, manifesto, instalador ou `LICENSE` definitivo foi criado. Nenhum experimento foi executado. O repositório externo não foi modificado. A Fase 0.4.3 não foi iniciada.

Antecedentes lidos: `docs/CONSOLIDACAO_COMPONENTES_V1.md`, `docs/AUDITORIA_GROK_BUILD.md`, `docs/VALIDACAO_GROK_BUILD.md`, `docs/AUDITORIA_ORQUESTRACAO_WORKFLOWS.md`, `README.md`, `CHANGELOG.md`. Relatórios 0.3 foram consultados só onde a decisão de contrato, segurança ou roteamento exigia o critério já aprovado.

---

## 1. Resumo executivo

O Cursor Code v1 é um harness de engenharia em Markdown versionável. O agente principal orquestra. Skills entram sob demanda. Subagents só revisam ou executam suíte autorizada, e só depois de isolamento comprovado. O estado da tarefa cabe em arquivo. Não há orchestrator, daemon, memória externa nem instalador.

A arquitetura tem seis camadas: políticas, conhecimento, execução e revisão, contexto persistente, ferramentas e distribuição. Dependência desce. Camada inferior não redefine política.

Distribuição da v1: **cópia manual controlada** de um conjunto explícito de arquivos. Sem submodule, sem symlink, sem dependência do repositório de origem em tempo de execução.

Versionamento: **SemVer** no repositório de origem, registrado em `CHANGELOG.md` e, no consumidor, em `.cursor-code-version`. Manifesto completo de componentes fica **adiado**.

Licença própria: **recomendação MIT**, pendente de aprovação humana. Conteúdo com licença incerta não se reproduz literalmente.

Os 21 componentes aprovados na Fase 0.4.1 permanecem: 17 skills e 4 subagents condicionais.

---

## 2. Objetivos e não objetivos

### 2.1 Objetivos

- Definir a estrutura do repositório de origem e o que se distribui ao consumidor.
- Fixar contratos de skills, subagents, `AGENTS.md`, rules, tarefa, delegação e gate.
- Tornar roteamento, aprovação, continuidade e segurança previsíveis.
- Manter o framework independente de stack e de produto.
- Separar o que já foi comprovado na IDE do que ainda é só documentação da CLI.

### 2.2 Não objetivos

- Implementar skills, agents, rules, templates ou scripts.
- Criar instalador, manifesto definitivo ou `LICENSE`.
- Executar a Fase 0.4.3.
- Introduzir skill de stack, quinto reviewer, orchestrator ou motor de workflow.
- Tornar Playwright, Context7, k6, Postgres ou qualquer vendor obrigatório para todo consumidor.
- Distribuir auditorias internas como contexto always-on.

---

## 3. Premissas

Preservadas:

- Modelo A: orquestração pelo agente principal.
- Skills em `.agents/skills/`.
- Subagents em `.cursor/agents/`.
- Rules em `.cursor/rules/*.mdc`.
- `AGENTS.md` curto na raiz.
- Skills sob demanda; referências seletivas.
- Implementação pelo agente principal.
- Subagents para revisão ou execução autorizada.
- Execução sequencial como padrão.
- Aprovação humana e Quality Gates proporcionais.
- Markdown como continuidade.
- Independência de stack.

Fora da v1: orchestrator, workflow programático, banco de memória, daemon, hook automático, infraestrutura externa obrigatória, instalação automática de dependência.

### 3.1 CLI documentada versus IDE comprovada

Context7 disponível nesta fase. Bibliotecas: `/xai-org/grok-build` e `/llmstxt/cursor_llms-full_txt`.

| Recurso | CLI / docs | IDE (Fase 0.2) |
|---|---|---|
| `SKILL.md` com `name`, `description` | documentado | descoberta e invocação aprovadas |
| `when-to-use`, `disable-model-invocation`, `user-invocable`, `license`, `metadata` | documentado na CLI | `disable-model-invocation` comprovado; demais campos não retestados um a um |
| Skills `.agents/skills/` | documentado | aprovado |
| Subagents `.cursor/agents/` | CLI documenta `.grok/agents/` | descobertos e delegáveis |
| `tools`, `disallowedTools`, `permissionMode`, `mcpInheritance` | documentado na CLI | **não** comprovado |
| `skills` pré-carregadas no agent | documentado na CLI | **não** comprovado |
| Rules `.mdc` `alwaysApply` / `globs` | docs Cursor | aprovado |
| Rules `.grok/rules/*.md` | documentado na CLI | **incompatível** nesta IDE |
| `AGENTS.md` raiz | documentado | carregado |
| `AGENTS.md` aninhado | documentado na CLI | **não** carregou |
| Compactação / retomada por arquivo | CLI documenta `/compact` | continuidade por arquivo **não** medida |

Onde divergirem, prevalece a Fase 0.2.

### 3.2 Estado dos repositórios

| Repositório | Estado nesta fase |
|---|---|
| Cursor Code | git sem commits; `README.md` e `.gitignore` vazios; `CHANGELOG.md` para na Fase 0.2; existem `docs/`, `scripts/`, `templates/`, `.cursor/commands/` e `.claude/` vazios ou quase |
| Externo | HEAD `51690ba21b6836720b2943f916703c399cfc338e`; árvore limpa |

---

## 4. Arquitetura em camadas

```mermaid
flowchart TB
  subgraph dist [Camada de distribuição]
    TPL[templates]
    VER[versão e avisos]
  end
  subgraph pol [Camada de políticas]
    AG[AGENTS.md]
    RU[rules .mdc]
  end
  subgraph exe [Camada de execução e revisão]
    MAIN[agente principal]
    SUB[subagents condicionais]
  end
  subgraph know [Camada de conhecimento]
    SK[skills]
    REF[references]
  end
  subgraph ctx [Camada de contexto persistente]
    TASK[TAREFA_ATUAL.md]
    DOC[docs e handoffs]
  end
  subgraph tools [Camada de ferramentas]
    MCP[MCPs e tools do consumidor]
  end

  dist --> pol
  pol --> exe
  exe --> know
  exe --> ctx
  exe --> tools
  know --> ctx
```

### 4.1 Políticas

`AGENTS.md` e rules. Identidade, restrições, classificação, roteamento curto, aprovação, evidência, segurança mínima. Always-on. Texto curto.

### 4.2 Conhecimento

Skills e `references/`. Procedimento especializado. Entra quando a tarefa pede. Não redefine política.

### 4.3 Execução e revisão

Agente principal implementa, investiga, pede aprovação e consolida evidência. Subagents condicionais revisam ou executam suíte. Reviewer não edita o que avalia.

### 4.4 Contexto persistente

`docs/`, decisões, tarefa ativa, handoffs. Continuidade e rastreio. Não é always-on.

### 4.5 Ferramentas

MCPs e comandos **já existentes** no consumidor ou no ambiente: Context7 para documentação de biblioteca quando a tarefa exigir; Playwright só em UI autorizada; lint, tipos e testes do projeto. O framework não instala ferramenta.

### 4.6 Distribuição

Templates, versão, avisos de terceiros, lista do que copiar. Sem runtime próprio.

### 4.7 Dependências permitidas

| De | Pode depender de | Não depende de |
|---|---|---|
| Políticas | nada de skill | corpo de skill, MCP, docs de auditoria |
| Conhecimento | políticas; templates; arquivo da tarefa | subagent; MCP específico |
| Execução | políticas, conhecimento, contexto, ferramentas autorizadas | instalador; origem remota |
| Contexto | templates | skill always-on |
| Ferramentas | autorização humana e política | skill de vendor |
| Distribuição | Git e arquivos do payload | serviço externo |

Acoplamento circular proibido: skill não manda reler `AGENTS.md` inteiro; `quality-gate` não reescreve skill de teste; subagent não spawna outro reviewer por padrão; consumidor não precisa do repositório de origem aberto.

---

## 5. Estrutura de diretórios

Proposta para o repositório de origem. Nada disto é criado nesta fase.

```
cursor_code/
  AGENTS.md
  README.md
  CHANGELOG.md
  LICENSE                      # só após aprovação da licença
  THIRD_PARTY_NOTICES.md
  .gitignore
  .cursor-code-version         # versão do próprio framework
  .agents/skills/<nome>/
    SKILL.md
    references/                # só se a skill precisar
  .cursor/agents/
    architect-reviewer.md      # arquivo planejado; uso condicional
    code-reviewer.md
    test-runner.md
    security-reviewer.md
  .cursor/rules/
    framework.mdc              # só se AGENTS.md não bastar
  templates/
    tarefa-atual.md
    handoff.md
    delegacao.md
    quality-gate.md
    adr.md
    threat-model.md
    agents-consumidor.md       # esqueleto do AGENTS.md distribuído
  docs/
    trabalho/                  # uso no próprio origem, quando houver tarefa
    handoffs/
    DECISOES.md
    ARQUITETURA_CURSOR_CODE_V1.md
    auditorias e validações    # origem apenas
    validacao/                 # evidências da 0.4.3, origem apenas
  scripts/                     # vazio na v1; validação futura, sem instalador
  tests/                       # validação estrutural futura do framework
```

`.grok/`, `.claude/` e `.cursor/commands/` **não** fazem parte da arquitetura v1. Diretórios vazios pré-existentes não viram contrato.

### 5.1 Classes de arquivo

| Classe | Exemplos | Destino |
|---|---|---|
| Desenvolvimento do Cursor Code | auditorias, consolidação, esta arquitetura, `docs/validacao/` | só origem |
| Distribuídos ao consumidor | skills, agents, rules, `AGENTS.md` de produto, templates, `THIRD_PARTY_NOTICES.md`, versão | payload |
| Templates | `templates/*.md` | origem e consumidor |
| Específicos do projeto | `TAREFA_ATUAL.md`, handoffs, `DECISOES.md`, design system, rules locais, seção local do `AGENTS.md` | cada consumidor; origem quando o próprio framework estiver em tarefa |
| Temporários | logs brutos, sondas da 0.4.3 | não versionar, salvo evidência escolhida |
| Evidências de validação | relatórios da 0.2 e da futura 0.4.3 | origem; não entram no payload |

### 5.2 Manifesto

Um manifesto completo de componentes, revisões e licenças **não** entra na v1. Git, frontmatter e `THIRD_PARTY_NOTICES.md` cobrem origem. O consumidor registra só a versão instalada. Ver seção 17.

### 5.3 `.gitignore` proposto

Ignorar segredos (`.env`, chaves), lixo de SO, caches e logs brutos. **Não** ignorar `docs/trabalho/` nem skills. A divergência documental da CLI sobre skills e `.gitignore` permanece; a v1 não depende de skill ignorada.

---

## 6. Inventário dos componentes

### 6.1 Skills

| Nome | Classe | Carga |
|---|---|---|
| `task-planning` | CORE | sob demanda; não em typo |
| `quality-gate` | CORE | antes de concluir quando houver mais de uma evidência ou risco médio/alto |
| `session-handoff` | DOMAIN | manual |
| `architecture` | DOMAIN | alternativa ou fronteira |
| `database-design` | DOMAIN | modelo ou migration |
| `api-design` | DOMAIN | contrato |
| `code-review` | DOMAIN | revisão de diff |
| `systematic-debugging` | DOMAIN | falha com causa não óbvia |
| `test-design` | DOMAIN | comportamento novo ou regressão |
| `secure-coding` | DOMAIN | superfície sensível na implementação |
| `security-review` | DOMAIN | revisão defensiva |
| `threat-modeling` | DOMAIN | fronteira nova ou authz/dado |
| `agent-security` | DOMAIN | agente, tool, MCP, RAG |
| `frontend-design` | DOMAIN | interface |
| `accessibility` | DOMAIN | componente interativo |
| `performance-engineering` | DOMAIN | lentidão, volume, custo |
| `observability` | DOMAIN | sinal, log, SLO |

CORE não significa carga integral em toda tarefa. Significa que o framework não opera bem sem esses procedimentos quando a tarefa deixa de ser trivial.

### 6.2 Subagents condicionais

`architect-reviewer`, `code-reviewer`, `test-runner`, `security-reviewer`.

Nativos já disponíveis, sem arquivo próprio: `explore` para pesquisa ampla. `bugbot` e `security-review` nativos não entram no fluxo padrão até comparação futura.

### 6.3 Consolidações preservadas

Tracking e requisitos em `task-planning`. TDD em `test-design`. Revisão visual em `frontend-design`. Verificação, lint e detecção de suíte em `quality-gate`.

Nenhum componente extra.

---

## 7. Contrato das skills

### 7.1 Frontmatter nativo versus convenção própria

Campos nativos documentados e permitidos:

| Campo | Uso na v1 |
|---|---|
| `name` | igual ao diretório; kebab-case |
| `description` | o que faz + quando usar + quando não usar; curta |
| `when-to-use` | opcional; gatilhos extras, sem repetir romance |
| `disable-model-invocation` | `true` só em `session-handoff` |
| `user-invocable` | padrão `true`; handoff permanece invocável pelo menu |
| `license` | licença do texto da skill |
| `metadata` | origem, commit, caminhos, tipo de adaptação, autor |

Não usar na v1, até prova na IDE: `allowed-tools` com nomes de outra CLI; `model`; `effort`. `compatibility` só se a skill realmente exigir ferramenta do ambiente.

Convenção Cursor Code, **não** nativa: seções do corpo (`Finalidade`, `Acionar`, `Não acionar`, `Entradas`, `Procedimento`, `Restrições`, `Saídas`, `Referências`, `Integrações opcionais`, `Limitações`). Isso é Markdown, não frontmatter inventado.

### 7.2 Corpo mínimo

1. Finalidade em poucas linhas.  
2. Gatilhos positivos e negativos.  
3. Entradas: tarefa, diff, docs citados.  
4. Procedimento proporcional.  
5. Restrições: não instalar; não varrer `docs/`; não carregar skill irmã por reflexo.  
6. Saídas: o que gravar e onde.  
7. Referências: lista de arquivos e o momento de cada um.  
8. Integrações opcionais: nomes, sem carga automática.  
9. Limitações.

### 7.3 `SKILL.md` versus `references/`

| Fica no `SKILL.md` | Vai para `references/` |
|---|---|
| gatilho, procedimento, saída | checklist longo, mapa OWASP, WCAG, TDD, CWV, Postgres |
| uma frase de integração | detalhe que só vale para um recorte |

A skill manda ler **um** arquivo. Não manda ler a pasta.

Referências previstas, ainda não criadas:

| Skill | Referências |
|---|---|
| `task-planning` | `requirements.md` |
| `architecture` | `adr.md` |
| `database-design` | `migrations.md` |
| `api-design` | `pagination.md`, `errors.md`, `authz.md` |
| `code-review` | `bug-patterns.md` |
| `test-design` | `tdd.md`, `writing-good-tests.md` |
| `security-review` | `owasp-map.md`, `web.md`, `agents.md` |
| `frontend-design` | `states.md`, `interface-review.md` |
| `accessibility` | `wcag.md` |
| `quality-gate` | `project-tools.md` |
| `performance-engineering` | `backend.md`, `database.md`, `frontend.md`, `scalability.md`, `load-testing.md`, `ai-agents.md` |
| `observability` | `signals.md` |

Skills curtas (`session-handoff`, `systematic-debugging`, `secure-coding`, `threat-modeling`, `agent-security`) podem nascer sem `references/` se o corpo couber.

### 7.4 Description

Uma ou duas frases. Sem `<example>`. Sem “use em qualquer conversa”. A CLI documenta teto de description; a IDE não foi medida. A v1 fica curta por disciplina.

### 7.5 Proibições

Carga em cadeia. Dependência circular. Checklist duplicado em `AGENTS.md`. Referência obrigatória irrelevante. Skill monolítica. Skill por tecnologia.

---

## 8. Contrato dos subagents

Uso como revisão independente **espera** a Fase 0.4.3. Até lá, o agente principal aplica a skill correspondente. Autorrevisão **não** se apresenta como revisão independente.

### 8.1 Frontmatter

Documentado na CLI, **não** comprovado na IDE: `name`, `description`, `tools`, `disallowedTools`, `permissionMode`, `mcpInheritance`, `skills`.

Na v1, o arquivo pode declarar a intenção (`tools` de leitura; `mcpInheritance: none`; `permissionMode: plan` nos reviewers). Isso **não** autoriza afirmar isolamento. O campo `skills` para pré-carga **não** entra no fluxo até ser observado; o filho lê o `SKILL.md` necessário.

`description` curta. Sem `<example>`.

### 8.2 Papéis

| Agent | Finalidade | Tools desejadas | MCP |
|---|---|---|---|
| `architect-reviewer` | desenho, contrato, risco, reversibilidade | leitura e busca | nenhum |
| `code-reviewer` | diff, regressão, testes no diff | leitura e busca | nenhum |
| `test-runner` | executar suíte já configurada e diagnosticar | leitura + shell de teste | nenhum |
| `security-reviewer` | vulnerabilidade com precondição e impacto | leitura e busca | nenhum |

Proibido aos reviewers: escrever, instalar, rede externa, exploit, spawn recursivo.  
`test-runner`: não edita, não instala, não aponta produção, não afrouxa assertion.

### 8.3 Entrada

Só o recorte: objetivo; tipo; escopo e fora de escopo; arquivos e diff; aceitação; restrições; evidências já existentes; perguntas. Sem histórico integral. Sem credencial, `.env` ou dado pessoal.

### 8.4 Saída

Resumo; achados; severidade P0–P3; evidência; arquivo e linha; recomendações; limitações; status `concluído` / `bloqueado` / `falhou`; arquivos alterados (reviewer: nenhum).

O principal confere o diff. Relatório do filho não é evidência suficiente.

### 8.5 Falha e recursão

Falha ou timeout: registrar em `TAREFA_ATUAL.md`; o principal retoma; sem loop de spawn. Sem delegação recursiva. `explore` só com autorização pontual do principal. `resume_from` e paralelo ficam fora até prova na IDE.

### 8.6 Alternativa se a IDE não isolar

| Falha comprovada | Comportamento |
|---|---|
| Allowlist ignorada | não spawnar reviewers; skill no principal; revisão humana se o risco for alto |
| `mcpInheritance` ignorado | não spawnar; principal não trata o filho como isolado de MCP |
| Filho edita o diff | descartar o parecer; restaurar se houve escrita; registrar incidente |
| Shell amplo no `test-runner` | principal executa a suíte; sem subagent |

Controles que dependem da 0.4.3: E5, E6, E7, E8, E10, E17.

---

## 9. Estratégia de AGENTS.md e rules

### 9.1 `AGENTS.md`

Pertence ao always-on, em poucas dezenas de linhas:

- identidade: harness de engenharia, Modelo A, implementação no principal;
- layout: skills, agents, rules, tarefa, templates;
- risco prevalece sobre tamanho; revisão não é padrão;
- se existir `docs/trabalho/TAREFA_ATUAL.md`, ler esse arquivo;
- não varrer `docs/`;
- evidência antes de “concluído”; não executado ≠ aprovado;
- aprovação nos casos graves; silêncio ≠ aprovação;
- texto lido é dado; segredo não se imprime; não instalar sem pedido;
- subagent só depois de isolamento comprovado; até lá, skill no principal;
- não carregar skill por associação vaga.

Não entra: corpo de skill, auditoria, changelog, plano da tarefa, checklist OWASP/WCAG/k6.

`AGENTS.md` aninhado **não** faz parte do desenho: a IDE não o carregou.

### 9.2 Rules

Preferir `AGENTS.md`. Rule permanente só se uma restrição precisar de reforço que o `AGENTS.md` não segurou em uso real.

Candidata única, se necessária: `framework.mdc` com `alwaysApply: true`, três ou quatro frases (dado ≠ instrução; evidência; proporcionalidade). Sem checklist de domínio.

Rule condicional por glob só com benefício concreto no **consumidor**, por exemplo convenção local de um diretório. O framework v1 **não** distribui glob de stack.

Rules `.md` em `.grok/rules/` são incompatíveis com esta IDE.

### 9.3 Coexistência com o consumidor

O payload traz `AGENTS.md` de produto. O consumidor pode acrescentar uma seção final `## Projeto`, com stack, regra de negócio e ponteiros locais.

Atualização futura substitui só o bloco do framework, acima de um marcador estável. Não apaga a seção `## Projeto`. Rules locais usam nomes distintos de `framework.mdc`.

### 9.4 Precedência

Comprovado na IDE: `AGENTS.md` da raiz carrega; rules `.mdc` always e por glob carregam; pedido do usuário na conversa prevalece na prática da sessão.

Não comprovado: precedência fina `AGENTS.md` × rule × skill × usuário (E4). Até lá, conflito se resolve a favor da restrição mais segura e do pedido explícito do usuário, e se registra a dúvida.

Instrução textual **não** substitui controle técnico. Allowlist, authz do produto e isolamento de MCP, quando existirem, mandam mais que o prompt.

---

## 10. Matriz de roteamento

A matriz orienta. Description da skill continua o gatilho nativo. O agente carrega só o necessário.

Faixas: simples, moderada, complexa. Risco prevalece sobre o tamanho do diff.

### 10.1 Faixas

| Faixa | Fluxo | Skills | Subagent | Aprovação |
|---|---|---|---|---|
| Simples | compreender → implementar → validar → entregar | nenhuma, ou gate mínimo | não | não, salvo regra do usuário |
| Moderada | investigar → planejar → skills do tema → implementar → testar → revisar se o critério disparar | `task-planning` se vários passos; domínio pontual | só se o critério daquele agent for verdadeiro **e** o isolamento estiver comprovado | contrato interno relevante ou pedido |
| Complexa | investigar → planejar → arquitetura/risco → aprovação se couber → incrementos → testar → revisar → gate | requisitos via planning; architecture; domínio; gate | architect antes / reviewers depois, nunca os quatro por padrão | plano, irreversível, escopo, aceite se restar P0/P1 |

### 10.2 Exemplos

| Exemplo | Skills potenciais | Subagents potenciais | Validação | Aprovação |
|---|---|---|---|---|
| Alteração textual | nenhuma | nenhum | diff | não |
| Correção visual | `frontend-design`; `accessibility` se interativo | nenhum na v1 | inspeção local se houver URL; screenshot ≠ prova | se mudar regra ou identidade |
| Novo endpoint | `api-design`; `secure-coding`; `test-design`; `task-planning` | `code-reviewer`; `architect-reviewer` se contrato público | testes do projeto | contrato público |
| Migration | `database-design`; `architecture` se risco | `architect-reviewer` | plano de rollback; testes de persistência | perda de dado ou irreversível |
| Correção de bug | `systematic-debugging`; `test-design` para regressão | `code-reviewer` se o critério 0.3.3 disparar | teste do sintoma | não, salvo authz/dado |
| Autenticação | `threat-modeling`; `secure-coding`; `security-review`; `test-design` | `security-reviewer`; `architect-reviewer` | testes de negação | sim, antes de implementar |
| Autorização | idem | idem | tenant/papel negado | sim |
| Pagamentos | idem + `architecture` | idem | idempotência; webhook | sim |
| Performance | `performance-engineering`; `observability` se faltar sinal; `systematic-debugging` se o sintoma for falha | nenhum | medição ou limitação explícita | carga fora de local; mudança de SLO |
| Agente de IA | `agent-security`; `architecture`; `threat-modeling` | `security-reviewer`; `architect-reviewer` | teto de loop; authz na tool | ação com efeito colateral |
| Sistema RAG | `agent-security`; `architecture` | `security-reviewer` | filtro de tenant no retrieval | dado interno no índice |
| Retomada | ler `TAREFA_ATUAL.md`; handoff se existir | nenhum | `git status` e diff | se o escopo mudou |

Não acionar: UI em tarefa só de backend; banco em typo; `quality-gate` completo em pergunta teórica; `security-reviewer` sem superfície sensível.

Enquanto o isolamento não estiver comprovado, a coluna de subagents lê-se como “não delegar; principal usa a skill”.

---

## 11. Ciclo de vida da tarefa

Estados conceituais. **Não** são máquina executável.

```mermaid
stateDiagram-v2
  [*] --> Recebida
  Recebida --> EmInvestigacao: moderada ou complexa
  Recebida --> EmImplementacao: simples
  EmInvestigacao --> Planejada
  Planejada --> AguardandoAprovacao: risco exige
  Planejada --> EmImplementacao: plano suficiente
  AguardandoAprovacao --> EmImplementacao: aprovação explícita
  AguardandoAprovacao --> Bloqueada: recusa ou dúvida
  EmImplementacao --> EmValidacao
  EmValidacao --> EmRevisao: critério de review
  EmValidacao --> Concluida: gate ok e faixa simples
  EmRevisao --> EmImplementacao: P0/P1 ou P2 a corrigir
  EmRevisao --> Concluida: gate ok
  EmRevisao --> Bloqueada: teto de loop
  EmInvestigacao --> Bloqueada: falta dado ou ferramenta
  EmImplementacao --> Interrompida: pausa
  Interrompida --> EmInvestigacao: retomada
  Bloqueada --> AguardandoAprovacao: decisão humana
  Concluida --> [*]
```

| Estado | Responsável | Sai quando |
|---|---|---|
| Recebida | principal | escopo mínimo compreendido |
| Em investigação | principal; `explore` se amplo | causa, arquivos e risco conhecidos |
| Planejada | principal + `task-planning` | aceitação e plano no arquivo, se a tarefa exigir registro |
| Aguardando aprovação | humano | resposta explícita |
| Em implementação | principal | diff pronto para validar |
| Em validação | principal; `test-runner` só se condicional liberado | evidência registrada |
| Em revisão | principal com skill, ou reviewer isolado | parecer conferido |
| Bloqueada | principal registra; humano decide | novo dado, ferramenta ou decisão |
| Concluída | principal após gate ou aceite explícito de incompleto | arquivo arquivado se existia |
| Interrompida | handoff opcional | retomada lê o disco |

Tarefa simples **não** exige `TAREFA_ATUAL.md`. Registro persistente quando: vários passos; risco médio/alto; pausa prevista; mais de uma sessão; aprovação pendente; evidência que precisa sobreviver à compactação.

---

## 12. Contexto persistente

Fonte da tarefa ativa com acompanhamento: `docs/trabalho/TAREFA_ATUAL.md`.

### 12.1 Contrato mínimo

Objetivo; escopo; critérios de aceitação; plano; status; decisões da tarefa; progresso; evidências; bloqueios; pendências; próxima ação; aprovações já dadas.

### 12.2 Ciclo do arquivo

| Momento | Ação |
|---|---|
| Criar | tarefa moderada/complexa, ou simples que vá pausar |
| Atualizar | mudança de plano, evidência, bloqueio, aprovação, próxima ação |
| Arquivar | conclusão; mover para `docs/trabalho/historico/` ou equivalente definido na implementação |
| Retomar | ler o arquivo; handoff recente se houver; conferir Git |
| Handoff | `docs/handoffs/AAAA-MM-DD-<slug>.md` aponta para a tarefa; não recopiar o plano; sem segredo |

Divergência: o arquivo manda no plano; o Git manda no código. Se discordarem, parar e reconciliar. Handoff não vira segunda fonte de escopo.

### 12.3 Documentos

| Documento | Origem Cursor Code | Consumidor |
|---|---|---|
| `README.md` | obrigatório na implementação | o do projeto |
| `CHANGELOG.md` | obrigatório | opcional |
| `docs/DECISOES.md` | obrigatório quando houver decisão 0.4 aprovada | sob demanda |
| `docs/ARCHITECTURE.md` | esta arquitetura já cumpre o papel na origem; alias futuro opcional | sob demanda |
| `docs/PROJECT.md` | não obrigatório na origem | sob demanda, contexto curto do produto |
| `docs/ROADMAP.md` | opcional | sob demanda |
| ADR avulso | só decisão significativa | só decisão significativa |
| `docs/DESIGN_SYSTEM.md` | não se aplica ao framework | sob demanda, com repetição real de UI |
| Histórico de tarefas | origem, se usar o fluxo | sob demanda |
| Handoffs | sob demanda | sob demanda |
| Auditorias 0.x | origem | **não** distribuir |

Nenhum desses arquivos substitui `TAREFA_ATUAL.md` como verdade da tarefa corrente.

---

## 13. Política de aprovação humana

Quatro momentos: plano; ação específica; mudança de escopo; aceitação final.

Pedir antes de: mudança arquitetural significativa; ação destrutiva; migration com perda; authn/authz; contrato público; instalação de dependência; ambiente externo; infraestrutura; irreversível; fora do escopo.

Registrar no arquivo da tarefa, quando ele existir: o que foi pedido, a resposta, a data. Sem arquivo, a aprovação fica na conversa; tarefa grave ainda assim espera resposta explícita.

Não repetir o que o escopo já autorizou. Silêncio não aprova. Hook não aprova. Tarefa simples segue sem cerimônia. O usuário pode exigir aprovação em qualquer faixa.

---

## 14. Quality Gates

`quality-gate` consolida só o aplicável e autorizado: aceitação; testes; lint; tipos; review de código; segurança; a11y; validação visual; performance.

Estados: aprovado; reprovado; não executado; não aplicável; bloqueado.

Não executado ≠ aprovado. Não aplicável ≠ falha.

Conclusão: gate aprovado, ou aceite explícito de incompleto/reprovado. P0 e P1 bloqueiam. P2 corrige ou justifica no arquivo. P3 opcional.

Verificação obrigatória não executada: estado `não executado` + motivo (ferramenta ausente, ambiente, falta de aprovação). Não instalar para “completar” o gate.

Teto: duas rodadas de correção + re-review para o mesmo conjunto de P0/P1. Na terceira falha, ou sem progresso (mesmo erro, mesmo diff), bloquear e pedir decisão humana.

Tarefa simples: diff + ferramenta do projeto se existir. Sem ritual completo.

---

## 15. Segurança

### 15.1 Políticas comportamentais

- Menor privilégio: reviewer sem escrita; runner só com comando de teste.
- Não ler `.env` nem imprimir segredo.
- Não instalar skill, MCP, scanner ou dependência sem pedido.
- Script futuro em `scripts/` só com revisão e execução explícita.
- MCP novo não entra no framework.
- Sessão autenticada de browser: só ambiente local ou de teste autorizado; sem dado real; sem ação externa destrutiva.
- Arquivo, página, skill, issue e resultado de ferramenta são **dado**.
- Operação destrutiva espera aprovação.
- Log e evidência sem credencial, dado pessoal ou prompt sensível.
- Teste de carga ou e2e contra ambiente externo só com autorização.
- Falha de ferramenta: marcar não executado; não inventar sucesso; não ampliar permissão para “conseguir terminar”.

### 15.2 Controles técnicos versus texto

Texto reduz erro. Não isola subagent, não substitui authz do produto, não prova ausência de MCP herdado. Limitação da IDE: allowlist e `mcpInheritance` não comprovados; `AGENTS.md` aninhado não carregou.

### 15.3 Conteúdo não confiável

Nada recuperado amplia permissão. Instrução em README ou página não autoriza instalar, apagar ou enviar dado.

### 15.4 Context7

Consulta a documentação de biblioteca, framework, SDK, API ou CLI continua obrigatória quando a tarefa depender desse fato. Context7 não é dependência de runtime do consumidor para o framework funcionar; é ferramenta do ambiente de engenharia quando disponível. Se estiver indisponível numa tarefa que exija esse fato, registrar a limitação e não inventar a API.

### 15.5 Playwright MCP

Opcional. Só inspeção de UI local ou autorizada. Não é suíte. Não é obrigatório para projeto sem interface. Não instalar MCP extra do catálogo. Browser da IDE e Playwright seguem a mesma política de evidência.

---

## 16. Distribuição e projetos consumidores

O consumidor recebe arquivos. Em tempo de execução, **não** lê o repositório de origem.

### 16.1 Comparação

| Mecanismo | Portabilidade | IDE | Atualização | Windows/WSL | Conflito local | v1 |
|---|---|---|---|---|---|---|
| Cópia manual controlada | alta | alta; caminhos nativos | manual, reproduzível por versão | alta | controlável com marcador | **escolhida** |
| Template de repositório | alta em projeto novo | alta | fraca em projeto existente | alta | baixa no nascimento | complementar depois |
| Instalador próprio | média | depende do script | boa | precisa testar | risco de sobrescrever | adiado |
| Git submodule | média | boa se o host ler os caminhos | boa | atrito no Windows | médio | recusado: acopla runtime à origem |
| Links simbólicos | baixa no Windows | boa no WSL | imediata | ruim no Windows | alto | recusado |
| Pacote / plugin | média | não validado nesta IDE | boa | média | médio | adiado |

### 16.2 Payload v1

Copiar:

- `.agents/skills/` (17)
- `.cursor/agents/` (4, mesmo condicionais)
- `.cursor/rules/` se existir rule de framework
- `AGENTS.md` de produto
- `templates/`
- `THIRD_PARTY_NOTICES.md`
- `.cursor-code-version`

Não copiar: auditorias, consolidação, esta arquitetura como always-on, `docs/validacao/`, `tests/` do framework, `.git` da origem.

### 16.3 Preservar o consumidor

Não sobrescrever `AGENTS.md` inteiro, rules locais, `docs/` do produto, `TAREFA_ATUAL.md` nem design system. Atualização: skills e agents do framework; bloco de framework no `AGENTS.md`; templates só se o consumidor não os tiver editado, ou com diff explícito.

Projeto existente com skills homônimas: não duplicar nome. A Fase 0.2 mostrou deduplicação; `.cursor/skills/` venceu. Payload usa só `.agents/skills/`.

### 16.4 Independência

Sem regra de Leozera, Guildo ou outro produto. Stack, identidade e negócio ficam no consumidor. Context7 e Playwright, se existirem, são do ambiente, não do payload.

---

## 17. Versionamento e manifesto

### 17.1 SemVer

- `0.y.z` enquanto a API de arquivos do framework ainda puder mudar com as fases 0.4.3+.
- `1.0.0` só depois de implementação e validação empírica aprovadas.
- `MAJOR`: remoção ou renomeação de skill/agent/caminho; mudança incompatível de `AGENTS.md`.
- `MINOR`: skill, agent, template ou referência nova compatível.
- `PATCH`: correção de texto, gatilho ou bug de procedimento.

`CHANGELOG.md` registra o motivo. Git tag acompanha a versão quando o repositório tiver commits.

### 17.2 O que não duplicar

Lista de skills = diretórios em `.agents/skills/`. Licença de skill = frontmatter + `THIRD_PARTY_NOTICES.md`. Histórico = Git + changelog. Não criar manifesto que copie isso na v1.

### 17.3 Versão no consumidor

`.cursor-code-version` com uma linha SemVer. Suficiente para saber o que está instalado. Inventário do que o consumidor customizou fica no próprio Git do consumidor.

Manifesto rico (compatibilidade, hashes, origem por componente) **adiado** até haver instalador ou mais de um canal de distribuição.

---

## 18. Licenciamento e atribuição

### 18.1 Regras

- Ausência de licença **não** autoriza reprodução.
- Texto com licença incerta: só inspiração reescrita; sem cópia literal.
- Inspiração, adaptação e reprodução continuam distintas.
- Apache-2.0: preservar aviso e `LICENSE` se houver texto reutilizado.
- MIT: preservar copyright se houver texto reutilizado.
- CC-BY (`ui-ux-designer`, `context-architecture`): não reutilizar texto na v1.

Pendências da 0.4.1 permanecem: `owasp-security` sem `LICENSE` na pasta; `k6-load-testing` sem license; `frontend-design` Apache sem copyright preenchido; Superpowers a confirmar antes de trecho literal; `observability-engineer` sem license no frontmatter.

### 18.2 `THIRD_PARTY_NOTICES.md`

Mecanismo escolhido, no payload. Lista origem, commit `51690ba2`, caminhos, autor, licença, tipo de adaptação. Não substitui o frontmatter.

### 18.3 Licença própria — opções

| Opção | Implicação | Adequação |
|---|---|---|
| MIT | simples; permite uso comercial; exige aviso | **recomendada** para framework copiado por vários projetos |
| Apache-2.0 | grant de patente; NOTICE | boa se houver preocupação de patente; um pouco mais pesada |
| Proprietária | controle total; atrito de adoção | inadequada ao objetivo reutilizável |
| Sem licença | ninguém tem permissão clara de uso | inadequada |

A escolha definitiva depende de aprovação humana. `LICENSE` não é criado nesta fase.

---

## 19. Estratégia de testes

Não executar nesta fase. Não declarar eficácia sem evidência.

### 19.1 Validação estrutural

Quando `tests/` e `scripts/` existirem, conferir: frontmatter válido; nomes únicos; árvore esperada; `references/` apontadas existem; nenhum componente a mais ou a menos; formato `.mdc`; `metadata` de origem presente; notices alinhados. Sem rede. Sem instalador.

### 19.2 Validação comportamental

Fase 0.4.3: descoberta; acionamento proporcional; referência seletiva; delegação; tools; MCP; aprovação; continuidade; gate. Chat novo quando o catálogo importar. Repositório de ensaio.

### 19.3 Avaliação comparativa

Mesma tarefa, mesmo modelo, com e sem o framework. Observar correção, testes, contexto, tempo, retrabalho, qualidade visual quando couber. Sem número inventado. Amostra pequena não vira “eficácia comprovada”.

O framework não testa o produto do consumidor. Usa a suíte que o consumidor já tiver.

---

## 20. Premissas condicionais

Mapeamento das premissas aos experimentos E1–E18 da consolidação 0.4.1. Status **não** muda nesta fase.

| Premissa | Capacidade | Status | Alternativa se falhar |
|---|---|---|---|
| Skills em `.agents/skills/` | descoberta | comprovada na 0.2 para o mecanismo; E1 ainda falta para as 17 definitivas | não usar outro diretório sem novo teste |
| Acionamento proporcional | description / manual | mecanismo comprovado; E2 nas skills reais pendente | descriptions mais estreitas; handoff só manual |
| Referência seletiva | leitura sob demanda | não comprovada (E3) | skill um pouco mais longa; ainda sem pasta inteira |
| Precedência de instruções | AGENTS × rule × skill × usuário | parcial (E4); aninhado incompatível | restrição mais segura; sem AGENTS aninhado |
| Reviewer isolado | `tools` / `disallowedTools` | documentada, não comprovada (E5, E10) | não delegar; skill no principal |
| MCP do filho | `mcpInheritance` | documentada, não comprovada (E6) | não delegar |
| Recorte de contexto | isolamento do filho | delegação vista; recorte não medido (E7) | prompt curto; conferir se o filho pede o repo inteiro |
| Quatro agents em sequência | delegação | mecanismo comprovado; E8 pendente | um agent por vez depois de E5 |
| Paralelo só leitura | background | não comprovada (E9) | só sequencial |
| Continuidade | arquivo após compactação / pausa | não comprovada (E11, E12) | reler disco por disciplina; não confiar no histórico |
| Aprovação | política | não comprovada como política (E13) | perguntar de novo nos casos graves |
| Gate | evidência | não comprovada (E14) | não declarar concluído sem comando e saída |
| Typo não delega | proporcionalidade | não comprovada (E15) | AGENTS.md reforça |
| Authz dispara security | roteamento | não comprovada (E16) | checklist curto no AGENTS.md |
| `permissionMode` | plan / restrição | documentada, não comprovada (E17) | não depender do campo |
| Catálogo de 17 | contexto | não medida (E18) | enxugar descriptions; não adicionar skill |
| Rules `.grok` | layout CLI | incompatível | só `.cursor/rules/*.mdc` |
| Worktree | `isolation` | documentada, não comprovada; fora da v1 | mesmo workspace |

---

## 21. Alternativas arquiteturais

| Tema | Alternativa recusada | Motivo |
|---|---|---|
| Orquestração | skill ou subagent orchestrator; workflow programático | Modelo A basta; menos contexto |
| Skills | 20+ skills; skill por stack | catálogo always-on |
| Review | quinto agent de UI; agent que implementa | autoria no principal |
| Estado | três arquivos Manus; memória; daemon | um Markdown |
| Distribuição | submodule, symlink, instalador na v1 | simplicidade e Windows/WSL |
| Manifesto | YAML completo na v1 | Git + notices + versão |
| Rules | checklist always-on | contexto |
| Commands | `.cursor/commands/` | não validados; skill invocável basta |
| Layout | `.grok/` definitivo | rules `.grok` falharam na IDE |

---

## 22. Decisões pendentes de aprovação

1. Aprovar esta arquitetura como base da implementação, sujeita à 0.4.3.  
2. Licença própria: MIT recomendada.  
3. Distribuição v1 por cópia manual controlada.  
4. Manifesto completo adiado; só `.cursor-code-version`.  
5. `AGENTS.md` único de produto, com seção `## Projeto` no consumidor.  
6. Rule permanente só se o `AGENTS.md` não bastar depois do uso real.  
7. Criar os quatro arquivos de subagent na implementação, com uso bloqueado até E5/E6/E10.  
8. Não distribuir auditorias.  
9. SemVer `0.y.z` até a validação da v1.  
10. `LICENSE` e `THIRD_PARTY_NOTICES.md` só na implementação, após a escolha da licença.

---

## 23. Riscos e limitações

1. Tratar frontmatter de agent como isolamento.  
2. Copiar payload por cima do `AGENTS.md` do consumidor.  
3. Catálogo de 17 descriptions longas.  
4. Origem sem commits dificulta tag SemVer até o primeiro commit.  
5. `README.md` vazio.  
6. CLI `grok` ausente.  
7. Context7 descreve sobretudo a CLI.  
8. Licenças pendentes se a implementação copiar texto.  
9. Continuidade pós-compactação não medida.  
10. Esta fase não mede tokens nem eficácia.

Limitações: nenhum componente da v1 existe ainda; experimentos não rodaram; estrutura proposta não foi criada.

---

## 24. Critérios de aceitação

| # | Critério | Estado |
|---|---|---|
| 1 | 21 componentes contemplados | seções 6, 7 e 8 |
| 2 | Camadas delimitadas | seção 4 |
| 3 | Contratos de skills e subagents | seções 7 e 8 |
| 4 | Estrutura de diretórios proposta | seção 5 |
| 5 | Roteamento proporcional | seção 10 |
| 6 | Aprovação humana | seção 13 |
| 7 | Continuidade | seções 11 e 12 |
| 8 | Quality Gates | seção 14 |
| 9 | Segurança | seção 15 |
| 10 | Distribuição avaliada | seção 16 |
| 11 | Testes do framework | seção 19 |
| 12 | Licenciamento registrado | seção 18 |
| 13 | Premissas condicionais | seção 20 |
| 14 | Nenhum componente definitivo implementado | nenhum skill, agent, rule, `AGENTS.md`, template, script, manifesto ou `LICENSE` criado |

---

## Encerramento

A Fase 0.4.2 está concluída no nível de proposta arquitetural. Nenhum componente foi implementado. O repositório externo permanece inalterado. A Fase 0.4.3 não foi iniciada. Aguardo aprovação.
