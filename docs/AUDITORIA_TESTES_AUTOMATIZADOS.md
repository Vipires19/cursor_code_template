# Auditoria de componentes de testes automatizados

**Fase:** 0.3.4  
**Data:** 22 de dezembro de 2026  
**Repositório principal:** `/home/vipires/projetos/cursor_code`  
**Repositório de referência (somente consulta):** `/home/vipires/projetos/claude-code-templates`  
**Commit analisado:** `51690ba21b6836720b2943f916703c399cfc338e` (`51690ba2`)  
**Assunto do commit:** `release: 1.35.0 with --ade (Rex plugins) (#2255)`  
**Estado do repositório de referência:** `main` alinhado com `origin/main`; árvore limpa após a consulta.

Nenhum componente foi instalado, copiado ou executado. Nenhum script externo, instalador, suíte de testes ou navegador foi executado. O repositório externo não foi modificado. A Fase 0.3.5 não foi iniciada.

Antecedentes lidos: `docs/AUDITORIA_GROK_BUILD.md`, `docs/VALIDACAO_GROK_BUILD.md`, `docs/AUDITORIA_CONTEXT_ENGINEERING.md`, `docs/AUDITORIA_PLANEJAMENTO_ARQUITETURA.md`, `docs/AUDITORIA_QUALIDADE_CODIGO.md`, `CHANGELOG.md`.

---

## 1. Resumo executivo

O catálogo de referência tem muitos artefatos com “test”, “TDD”, “QA”, “Playwright” ou “coverage” no nome. A maior parte é command Claude com `` !`cmd` ``, persona inflada, stub que aponta para um playbook, skill presa a uma stack, ou agent que mistura autoria, execução, segurança e performance.

O Cursor Code precisa de poucas peças, proporcionais ao risco da tarefa:

1. Transformar requisitos e critérios de aceitação em cenários observáveis, com caminhos de sucesso, falha, borda e invariantes.
2. Escolher o nível de teste adequado (unidade, integração, contrato, ponta a ponta, regressão) sem impor pirâmide percentual.
3. Detectar e executar **somente** as suítes já configuradas no projeto.
4. Escrever testes honestos: o teste nomeia a quebra que captura; a expectativa não é calculada pelo próprio código sob teste; mocks não escondem o comportamento.
5. Reproduzir bug com teste que falha, quando isso for viável, antes da correção.
6. Registrar evidência verificável: comando, código de saída, aprovados, reprovados, ignorados, não executados e limitações.
7. Impedir declaração de sucesso sem essa evidência.

Nenhum artefato externo entra sem adaptação. TDD **não** é regra universal: aplica-se quando o comportamento está bem definido; fica de fora de alteração trivial, exploração e mudança só visual.

| Classificação | Papel |
|---|---|
| ADOTAR | 0 |
| ADAPTAR | skill `test-driven-development` (proporcional), referência `writing-good-tests`, skill `test-detect` (só detecção e execução do que já existe), ideias de `generate-tests`, agent `test-runner` (reescrever), ideias de `flaky-test-triage` e `regression-triage` |
| ADIAR | padrões por stack, Playwright E2E versionado, `qa-test-planner`, mutação, propriedade, visual, carga, MCP de Playwright do catálogo |
| DESCARTAR | commands Claude, agents com métricas inventadas, TDD always-on, hooks Claude, loops de cobertura, skills Codex/Playwright CLI, pacote `qa-signoff` como dependência |

Recomendação de subagent: **um** agent de execução e diagnóstico, derivado de `test-runner`, sem escrita. Autoria de testes permanece no agente principal, com skill sob demanda. Revisão independente de testes cabe ao futuro `code-reviewer`. Não criar `qa-expert`, `test-automator`, `test-engineer`, `playwright-tester` e `test-generator` em paralelo.

A skill futura `quality-gate` consolida evidências. Ela não escreve testes, não substitui a suíte do projeto e não declara aprovado o que não foi executado.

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

O HEAD é o mesmo das Fases 0.3.1, 0.3.2 e 0.3.3. Não houve `git pull`, checkout nem alteração de arquivos no repositório de referência.

Licenças específicas observadas nesta fase:

| Componente | Licença | Atribuição |
|---|---|---|
| Maioria em `cli-tool/components/` | MIT do repositório | Manter aviso MIT se houver cópia substancial |
| `test-driven-development` | `license: MIT`; `LICENSE` Copyright (c) 2025 Jesse Vincent; origem `obra/superpowers` @ `22f0b463e7a5e579904dd6211a520321035526f7` | MIT + crédito |
| `playwright` (CLI) | Apache-2.0; `NOTICE.txt` cita `microsoft/playwright-cli` | Apache-2.0 se o texto for reutilizado |
| `webapp-testing` | Apache-2.0 em `LICENSE.txt` | Apache-2.0 se o texto for reutilizado |
| Pacote `qa-*` / `qa-signoff` | Apache-2.0 no `source.json`; origem `IvanRublev/qa-signoff` @ `f78662282c9abbd43b98c60a976258a5edf089a8` | `SKILL.md` ausente em `cli-tool/`; réplica no dashboard |
| `tdd-gate` | MIT; baseado em pm-workspace | Hook Claude; fora do layout aprovado |

---

## 3. Metodologia

1. Leitura dos relatórios das fases 0.1, 0.2, 0.3.1, 0.3.2 e 0.3.3 e do `CHANGELOG.md`.
2. Confirmação do HEAD do repositório de referência.
3. Consulta ao Context7, biblioteca `/xai-org/grok-build`, sobre `SKILL.md`, descoberta de skills, frontmatter de agents (`tools`, `disallowedTools`, `permissionMode`, `mcpInheritance`) e rules.
4. Busca seletiva em `cli-tool/components/` por `commands/testing/`, skills e agents com test/TDD/QA/Playwright/e2e, MCPs de Playwright, hooks de teste e quality-gates.
5. Leitura prioritária de `commands/testing/generate-tests.md` e dos demais commands de `testing/`. Leitura direcionada de skills, agents, referências e scripts. Scripts foram lidos; nenhum foi executado.
6. Consulta pontual ao dashboard só para o pacote `qa-*`, cujo `SKILL.md` não está no source tree.
7. Classificação contra o layout aprovado, a validação empírica da IDE e as auditorias anteriores, sem duplicar planejamento, arquitetura, revisão de código, debugging ou verificação de conclusão.

Classificações: **ADOTAR**, **ADAPTAR**, **ADIAR**, **DESCARTAR**. Impacto de contexto é qualitativo (tamanho em disco, gatilho, sobreposição). Não é medição de tokens.

Compatibilidade com a IDE (Fase 0.2):

- Skills em `.agents/skills/`; corpo lido quando a skill se aplica.
- Agents em `.cursor/agents/`; delegação observada.
- Rules em `.cursor/rules/*.mdc`.
- `AGENTS.md` da raiz carregado; aninhado não carregou.
- Subagents nativos observados: `generalPurpose`, `explore`, `cursor-guide`, `ci-investigator`, `bugbot`, `security-review`, `best-of-n-runner`.
- A CLI documenta `tools`, `disallowedTools`, `permissionMode` e `mcpInheritance`. A Fase 0.2 **não** comprovou que esta IDE aplica allowlist de tools nem herança seletiva de MCP.

A documentação Context7 descreve sobretudo a CLI. Onde CLI e IDE divergem, prevalece a Fase 0.2.

O Playwright MCP já está disponível neste ambiente (`user-Playwright`). Esta fase **não** abriu o navegador e **não** invocou essas tools. A presença do namespace no catálogo da sessão comprova disponibilidade da tool list; não comprova política de autenticação, isolamento de cookies nem adequação como suíte versionada.

---

## 4. Inventário dos componentes

Caminhos relativos a `cli-tool/components/`, salvo indicação. Tamanhos em bytes.

### 4.1 Prioridade: `testing/generate-tests` e commands de `testing/`

| Nome | Caminho | Tipo | Tamanho | Classe |
|---|---|---|---|---|
| generate-tests | `commands/testing/generate-tests.md` | command | 2 666 | DESCARTAR (veículo); ideias ADAPTAR |
| write-tests | `commands/testing/write-tests.md` | command | 2 247 | DESCARTAR |
| generate-test-cases | `commands/testing/generate-test-cases.md` | command | 2 349 | DESCARTAR |
| test-coverage | `commands/testing/test-coverage.md` | command | 2 448 | DESCARTAR |
| test-quality-analyzer | `commands/testing/test-quality-analyzer.md` | command | 2 356 | DESCARTAR |
| flaky-test-triage | `commands/testing/flaky-test-triage.md` | command | 6 949 | DESCARTAR (veículo); ideias ADAPTAR |
| regression-triage | `commands/testing/regression-triage.md` | command | 3 087 | DESCARTAR (veículo); ideias ADAPTAR |
| add-mutation-testing | `commands/testing/add-mutation-testing.md` | command | 2 572 | DESCARTAR |
| add-property-based-testing | `commands/testing/add-property-based-testing.md` | command | 2 431 | DESCARTAR |
| e2e-setup | `commands/testing/e2e-setup.md` | command | 2 306 | DESCARTAR |
| setup-comprehensive-testing | `commands/testing/setup-comprehensive-testing.md` | command | 2 382 | DESCARTAR |
| setup-load-testing | `commands/testing/setup-load-testing.md` | command | 2 437 | DESCARTAR |
| setup-visual-testing | `commands/testing/setup-visual-testing.md` | command | 2 457 | DESCARTAR |
| test-automation-orchestrator | `commands/testing/test-automation-orchestrator.md` | command | 2 446 | DESCARTAR |
| test-changelog-automation | `commands/testing/test-changelog-automation.md` | command | 2 322 | DESCARTAR |
| testing_plan_integration | `commands/testing/testing_plan_integration.md` | command | 2 344 | DESCARTAR |
| webapp-testing | `commands/testing/webapp-testing.md` | command | 3 316 | DESCARTAR |

### 4.2 Skills

| Nome | Caminho | SKILL.md / árvore | Classe |
|---|---|---|---|
| test-driven-development | `skills/development/test-driven-development/` | 11 033; árvore 21 080 | ADAPTAR |
| writing-good-tests | `skills/development/test-driven-development/references/writing-good-tests.md` | 8 977 | ADAPTAR |
| test-detect | `skills/development/test-detect/SKILL.md` | 3 955 | ADAPTAR |
| test-fixing | `skills/development/test-fixing/SKILL.md` | 2 974 | DESCARTAR |
| testing-patterns | `skills/development/testing-patterns/SKILL.md` | 5 851 | DESCARTAR |
| tdd-workflow | `skills/development/tdd-workflow/SKILL.md` | 2 813 | DESCARTAR |
| tdd-orchestrator | `skills/development/tdd-orchestrator/SKILL.md` | 10 288 | DESCARTAR |
| senior-qa | `skills/development/senior-qa/` | SKILL.md 4 461; árvore 18 677 | DESCARTAR |
| python-testing-patterns | `skills/development/python-testing-patterns/` | SKILL.md 1 429; playbook 21 557 | ADIAR |
| javascript-testing-patterns | `skills/development/javascript-testing-patterns/` | SKILL.md 1 360; playbook 25 843 | ADIAR |
| e2e-testing-patterns | `skills/development/e2e-testing-patterns/` | SKILL.md 1 386; playbook 14 545 | ADIAR |
| playwright | `skills/development/playwright/` | SKILL.md 3 798; árvore 22 877 | DESCARTAR |
| playwright-e2e-builder | `skills/development/playwright-e2e-builder/SKILL.md` | 21 227 | ADIAR |
| playwright-java | `skills/development/playwright-java/` | SKILL.md 13 679; árvore 47 771 | DESCARTAR |
| webapp-testing (development) | `skills/development/webapp-testing/` | SKILL.md 3 913; árvore 22 394 | ADIAR |
| webapp-testing (security) | `skills/security/webapp-testing/` | duplicata | DESCARTAR |
| playwright-skill | `skills/utilities/playwright-skill/` | SKILL.md 13 930; árvore 49 341 | DESCARTAR |
| qa-test-planner | `skills/ai-research/qa-test-planner/` | SKILL.md 18 921; árvore 74 490 | ADIAR |
| qa-write-spec e demais `qa-*` | `skills/development/qa-*/source.json` | só stub no source | DESCARTAR |
| verification-before-completion | `skills/development/verification-before-completion/SKILL.md` | 4 201 | já ADAPTAR na 0.3.3; não reclassificar |
| k6-load-testing | `skills/development/k6-load-testing/SKILL.md` | 14 425 | ADIAR (fase de performance) |

### 4.3 Agents

| Nome | Caminho | Bytes | Classe |
|---|---|---|---|
| test-runner | `agents/development-team/test-runner.md` | 6 808 | ADAPTAR |
| test-generator | `agents/development-team/test-generator.md` | 2 621 | DESCARTAR |
| test-engineer | `agents/development-tools/test-engineer.md` | 26 228 | DESCARTAR |
| qa-expert | `agents/development-tools/qa-expert.md` | 12 800 | DESCARTAR |
| test-automator | `agents/development-tools/test-automator.md` | 9 384 | DESCARTAR |
| test-automator | `agents/performance-testing/test-automator.md` | 1 144 | DESCARTAR (mesmo `name`) |
| playwright-tester | `agents/development-tools/playwright-tester.md` | 1 277 | DESCARTAR |
| tdd-red | `agents/data-ai/tdd-red.md` | 3 479 | DESCARTAR |
| tdd-green | `agents/data-ai/tdd-green.md` | 3 427 | DESCARTAR |
| tdd-refactor | `agents/security/tdd-refactor.md` | 4 727 | DESCARTAR |
| mcp-testing-engineer | `agents/mcp-dev-team/mcp-testing-engineer.md` | 5 007 | ADIAR |

### 4.4 MCP, hooks, loops e outros

| Nome | Caminho | Classe |
|---|---|---|
| playwright-mcp | `mcps/browser_automation/playwright-mcp.json` | DESCARTAR (MCP já configurado na IDE) |
| playwright-mcp-server | `mcps/browser_automation/playwright-mcp-server.json` | DESCARTAR |
| mcp-server-playwright | `mcps/browser_automation/mcp-server-playwright.json` | DESCARTAR |
| test-runner hook | `hooks/testing/test-runner.json` | DESCARTAR |
| tdd-gate | `hooks/quality-gates/tdd-gate.*` | DESCARTAR |
| subagent-report-verify | `hooks/quality-gates/subagent-report-verify.*` | ADIAR |
| test-coverage-loop | `loops/engineering/test-coverage-loop.md` | DESCARTAR |
| api-patterns/security-testing.md | `skills/development/api-patterns/` | já no recorte 0.3.2; segurança profunda fica para fase própria |

Duplicatas confirmadas: dois `test-automator`; dois `webapp-testing`; três JSON de MCP Playwright; TDD em skill, workflow, orchestrator e três agents; geração de testes em `generate-tests`, `write-tests`, `generate-test-cases`, `test-detect` e `test-generator`.

Componentes já auditados e **não** reclassificados: `systematic-debugging`, `verification-before-completion`, `lint-and-validate`, `code-reviewer`, `api-patterns`, `database-design`, skills de planejamento.

Não foi encontrado componente dedicado e maduro de **contract testing** (Pact, Schemathesis ou equivalente) no recorte lido. O tema aparece só como menção em checklists e commands genéricos.

---

## 5. Análise individual

Impacto de contexto: B baixo, M médio, A alto. Qualitativo.

### 5.1 `testing/generate-tests` — DESCARTAR o command; ADAPTAR as ideias

- **Caminho:** `commands/testing/generate-tests.md`
- **Tipo:** command Claude
- **Finalidade:** gerar arquivo de teste para um fonte ou componente.
- **Estrutura:** 2 666 bytes. Frontmatter: `allowed-tools: Read, Write, Edit, Bash`, `argument-hint`, `description`.
- **Dependências:** Node/`package.json` na detecção inicial; `$ARGUMENTS`; sintaxe `` !`cmd` `` e `@arquivo`.
- **Scripts:** o próprio command dispara `cat package.json`, `find` de `*.test.*`/`*.spec.*` e `npm run test:coverage`.
- **Compatibilidade:** commands planos não foram validados na Fase 0.2; o layout aprovado não usa commands como estrutura definitiva. A detecção ignora Pytest, Go, Cargo e o script `test` já definido no projeto. `npm run test:coverage` pode falhar ou instalar indiretamente.
- **Licença:** MIT do repositório.
- **Impacto:** B no arquivo; M se a geração varrer o repositório e a cobertura.
- **Qualidade:** o fluxo analisar → estratégia → mocks → unidade → integração → checagem é reconhecível. Há AAA, nomes de comportamento, pytest e table-driven. Há também **80%+ de cobertura**, mock amplo de I/O, e2e misturado com unidade, e detecção só JS na primeira linha.
- **Riscos:** gera testes depois do código, sem exigir falha observada; pode mockar o que deveria ser integração; cobertura percentual vira meta; command executa shell na carga.
- **Sobreposição:** `write-tests`, `generate-test-cases`, `test-detect` (modo generate), `test-generator`, `tdd`.
- **Alterações necessárias:** o veículo command sai. As ideias entram numa skill de desenho/autoria: ler o alvo, seguir convenções do projeto, cobrir sucesso/falha/borda, não impor 80%, não instalar framework.
- **Benefício concreto:** ponto de partida para transformar um arquivo ou comportamento em casos de teste.
- **Justificativa:** o command é o artefato pedido como prioridade, mas o formato, a detecção enviesada e a meta de 80% impedem adoção. O conteúdo útil é curto e reescrevível.

### 5.2 Demais commands de `testing/` — DESCARTAR

Todos usam `$ARGUMENTS`, `allowed-tools` Claude e, na maioria, `` !`comando` ``. A Fase 0.2 não validou esse contrato. Vários pedem instalação de framework, o que esta fase e o desenho do Cursor Code recusam.

| Command | Problema principal | Ideia reaproveitável |
|---|---|---|
| write-tests / generate-test-cases | checklist genérico; “advanced features” sem procedimento | partição de equivalência e bordas, já cobertas por desenho de cenários |
| test-coverage / test-quality-analyzer | prometem métricas, ROI e scoring sem ferramenta definida | cobertura só como evidência da ferramenta do projeto, nunca como qualidade |
| flaky-test-triage | command; 20 e 50 reruns fixos; `npm test` no fim | taxonomia de flake; não aumentar `sleep`; não skipar para ficar verde; detectar plugin Pytest antes de passar flag |
| regression-triage | command; bisect com script em `/tmp` | reproduzir o comando mais estreito; `git log`/`git show`; não descartar mudanças do usuário; 125 para falha de ambiente |
| add-mutation-testing / add-property-based-testing | instalam Stryker, Hypothesis, fast-check | técnicas futuras, só se o projeto já as tiver |
| e2e-setup / setup-comprehensive-testing | instalam Cypress/Playwright/Jest | o projeto alvo já deve ter a suíte, ou o usuário decide instalar |
| setup-load-testing | fase de performance | nenhum neste recorte |
| setup-visual-testing | validação visual versionada | distinguir screenshot MCP de baseline versionada |
| test-automation-orchestrator | orquestração de CI | execução fica no runner do projeto |
| test-changelog-automation | fora de testes de comportamento | nenhum |
| testing_plan_integration | plano genérico; default Cargo/npm | integração só quando houver fronteira real |
| webapp-testing (command) | “Playwright will be installed automatically” | nenhum; a skill homônima é o artefato melhor |

### 5.3 test-driven-development — ADAPTAR

- **Caminho:** `skills/development/test-driven-development/`
- **Tipo:** skill + `LICENSE` + `references/writing-good-tests.md`
- **Finalidade:** ciclo vermelho-verde-refatorar; teste que falha antes do código de produção.
- **Frontmatter:** `name`, `description` longa com “You MUST use this before writing or changing any production code, including one-line fixes”, `license: MIT`, `metadata` com autor Jesse Vincent, fonte obra/superpowers, versão `2.0.0`.
- **Dependências:** runner já existente (`node --test`, `python -m unittest`, `go test`, `cargo test`). Instalar `pytest` exige perguntar. Cita hook `tdd-gate`.
- **Scripts:** nenhum na skill. O hook associado é outro artefato.
- **Compatibilidade:** Markdown portátil. Description dispara em quase toda alteração. Exemplos em TypeScript/`npm test`, com ressalva de usar o comando do projeto.
- **Licença:** MIT, Jesse Vincent.
- **Impacto:** A se a description permanecer e a skill autoinvocar em typo; M depois de restringir o gatilho.
- **Qualidade:** alta no ciclo: observar a falha, falhar pelo motivo certo, código mínimo, suíte inteira antes de “pronto”, bug reproduzido por teste. A tabela de racionalizações é rígida demais para o Cursor Code. “Delete production code and start over” conflita com exploração e com aprovação humana.
- **Riscos:** TDD indiscriminado; apagar trabalho útil; tratar ausência de runner como licença para criar estrutura nova sem perguntar em projeto complexo.
- **Sobreposição:** `tdd-workflow`, `tdd-orchestrator`, agents `tdd-red`/`tdd-green`/`tdd-refactor`, `systematic-debugging`.
- **Alterações:** gatilho só com comportamento definido; exceções explícitas (trivial, exploratório, só visual, gerado, só config); crédito MIT; sem hook; sem “MUST” universal; runner = o do projeto.
- **Benefício:** disciplina de falha observada e de regressão em bugfix.
- **Justificativa:** é o melhor texto de TDD do catálogo; a política always-on contradiz a proporcionalidade pedida nesta fase.

### 5.4 writing-good-tests — ADAPTAR

- **Caminho:** `skills/development/test-driven-development/references/writing-good-tests.md`
- **Tipo:** referência da skill TDD
- **Finalidade:** testes que capturam quebra real; mocks no nível certo; mutation check mental.
- **Tamanho:** 8 977 bytes. Sem frontmatter próprio.
- **Qualidade:** a mais alta deste recorte para a seção 7 da tarefa. Cobre assertion espelhada, change detector, teste do mock, mock que engole efeito colateral, fixture incompleta, código de produção só para teste, integração quando o mock cresce, banco de produção proibido.
- **Impacto:** M se lida só ao escrever ou alterar teste.
- **Adaptação:** referência sob demanda da skill de testes; não carregar em `AGENTS.md`.
- **Justificativa:** cobre testes tautológicos, assertions insuficientes e mocks que escondem falha, sem impor stack.

### 5.5 test-detect — ADAPTAR

- **Caminho:** `skills/development/test-detect/SKILL.md`
- **Tipo:** skill, 3 955 bytes
- **Finalidade:** detectar framework e executar testes.
- **Frontmatter:** `name`, `description` com `/test-detect`. Sem `license`.
- **Dependências:** configs (`vitest.config.*`, `jest.config.*`, `playwright.config.*`, `pytest.ini`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `package.json` `scripts.test`).
- **Compatibilidade:** a ideia de detecção é exatamente a capacidade 9 e 13. O comando default `npx vitest run` / `npx playwright test` pode baixar pacote. “First match wins” escolhe unidade e silencia e2e. Modo `generate` duplica `generate-tests`. `$ARGUMENTS` é de command/skill Claude.
- **Impacto:** B.
- **Adaptação:** detectar configs e scripts; **preferir o script do projeto** (`npm test`, `pytest`, alvo de Makefile, job de CI); se várias suítes existirem, listar todas; não gerar teste neste passo; não instalar; se nada existir, registrar “não executado”.
- **Justificativa:** o framework precisa descobrir o que o projeto já tem. A skill atual mistura detecção, execução e geração, e assume `npx`.

### 5.6 test-runner — ADAPTAR (reescrever)

- **Caminho:** `agents/development-team/test-runner.md`
- **Tipo:** agent, 6 808 bytes
- **Finalidade:** executar suíte, analisar falha, diagnosticar, sem editar.
- **Frontmatter:** `name: test-runner`; description longa com dois `<example>`; `tools: Glob, Grep, Read, Bash, WebFetch, WebSearch, TodoWrite`; `model: sonnet`.
- **Dependências:** runner do projeto. Instrui a tratar exit code como verdade.
- **Compatibilidade:** agents `.cursor/agents/` foram descobertos. Nomes de tools são Claude. Allowlist **não** validada nesta IDE. `WebFetch`/`WebSearch`/`TodoWrite` são desnecessários para o núcleo.
- **Licença:** MIT do repositório.
- **Impacto:** A pela description; M depois de enxugar.
- **Qualidade:** o melhor agent do recorte. Separa diagnóstico de correção. Proíbe apagar, skipar ou afrouxar assertion para ficar verde. Distingue bug de implementação, bug de teste, ambiente e flake. Pede 2–3 reruns antes de declarar flake. Recusa instalar dependência e comando destrutivo sem aviso.
- **Riscos:** `Use PROACTIVELY` após cada feature; coverage % no resumo pode virar meta; `Bash` amplo; description cara na lista de delegação.
- **Sobreposição:** `test-fixing`, `systematic-debugging`, `ci-investigator` nativo, `flaky-test-triage`.
- **Alterações:** description curta; acionamento pelos critérios da seção 11; tools de leitura + shell de teste **depois** de validar isolamento; relatório no formato da seção 14; sem editar; sem instalar; citar suíte não executada.
- **Justificativa:** execução autorizada e diagnóstico isolado justificam um subagent. Este é o único agent do catálogo com contenção suficiente para adaptar.

### 5.7 qa-expert — DESCARTAR como agent; reter duas regras

- **Caminho:** `agents/development-tools/qa-expert.md`
- **Tipo:** agent, 12 800 bytes
- **Frontmatter:** description enorme com três `<example>`; `tools: Read, Grep, Glob, Bash, Write, Edit`; `model: sonnet`.
- **Qualidade útil:** não inventar cobertura, contagem de defeito ou score; não assumir 90%; métrica só com fonte; escopo pelo diff.
- **Problemas:** checklist de QA corporativo (mobile, UAT, cultura, staffing); invade segurança e performance; escreve arquivos; description inflada; “implement comprehensive QA strategies”.
- **Justificativa:** as duas regras de evidência cabem em `AGENTS.md` e no `quality-gate`. O agent duplicaria `quality-gate`, `code-reviewer` e o `test-runner`.

### 5.8 test-engineer — DESCARTAR

- **Caminho:** `agents/development-tools/test-engineer.md`
- **Tipo:** agent, 26 228 bytes
- **Frontmatter:** `Use PROACTIVELY`; `tools: Read, Write, Edit, Bash`.
- **Conteúdo:** pirâmide 70/20/10, threshold 80%, Jest, Playwright, docker-compose.test.yml, GitHub Actions, framework de performance em JavaScript.
- **Justificativa:** maior artefato do recorte; stack Node; percentuais universais; invade a fase de performance; um agent always-on com esse corpo inviabiliza o contexto.

### 5.9 test-automator (dois agents, mesmo `name`) — DESCARTAR

- `development-tools/test-automator.md` (9 384): description com examples longos; template de progresso com **842 testes, 83% coverage, 27 min, 98.5%** — números de exemplo que o próprio texto de `qa-expert` condena; `Query context manager`.
- `performance-testing/test-automator.md` (1 144): versão curta; `Use PROACTIVELY`; pirâmide e factories.
- **Justificativa:** colisão de `name`; métricas fictícias; construção de framework e CI, não engenharia de teste da tarefa. Instalação de pipeline fica fora desta fase.

### 5.10 test-generator — DESCARTAR

- **Caminho:** `agents/development-team/test-generator.md`, 2 621 bytes.
- **Tools:** leitura e busca; **não** inclui Write. Gera plano de casos, não arquivos.
- **Qualidade:** processo razoável (convenções, bordas, prioridade). Lê `CLAUDE.md`.
- **Justificativa:** a skill de desenho de cenários cobre isso sem mais um agent. Description extra na lista de delegação.

### 5.11 playwright-tester — DESCARTAR

- **Caminho:** `agents/development-tools/playwright-tester.md`, 1 277 bytes.
- **Tools:** `changes`, `codebase`, `edit/editFiles`, `playwright`, `runTests` — contrato de outra IDE.
- **Fluxo:** explorar o site com Playwright MCP, depois gerar testes TypeScript.
- **Justificativa:** tools incompatíveis; trata exploração MCP como etapa de geração; o Cursor Code já tem Playwright MCP e não deve acoplar geração de suíte a uma sessão de browser.

### 5.12 tdd-red / tdd-green / tdd-refactor — DESCARTAR

- Tools VS Code/GitHub (`github`, `edit/editFiles`, `runTests`).
- Três agents para um ciclo que uma skill proporcional cobre.
- `tdd-refactor` mistura segurança.
- **Justificativa:** redundância, tools incompatíveis, TDD fatiado em agents.

### 5.13 Skills TDD secundárias e padrões — DESCARTAR ou ADIAR

**tdd-workflow — DESCARTAR.** 2 813 bytes; ciclo correto, mas duplicata mais fraca. Tabela “When to Use” acerta ao marcar exploratório e UI layout como TDD baixo. Multi-agent RED/GREEN/REFACTOR é overengineering.

**tdd-orchestrator — DESCARTAR.** 10 288 bytes; description genérica (“Working on tdd orchestrator tasks”); persona de métricas, ML e governança multi-repo.

**testing-patterns — DESCARTAR.** Jest + React Native Testing Library. Anti-padrão de mock é bom; o veículo é stack-specific.

**test-fixing — DESCARTAR.** Assume `make test` e `uv run pytest`. O objetivo “fazer os testes passarem” sem a trava de `test-runner` aumenta o risco de afrouxar assertion. Debugging de suíte vermelha já está em `systematic-debugging` (0.3.3) e no `test-runner`.

**senior-qa — DESCARTAR.** Scripts de ~3 KB são scaffolding (`Running TestSuiteGenerator`). Referências são lorem de padrão. Não foram executados.

**python-testing-patterns / javascript-testing-patterns / e2e-testing-patterns — ADIAR.** `SKILL.md` é stub (“open implementation-playbook”). Os playbooks (14–26 KB) têm AAA, isolamento e pirâmide. São material de stack. No projeto alvo, Context7 + código existente bastam até haver necessidade demonstrada. O playbook Python cita Hypothesis e fixture de banco; o JS cita Vitest. Independência de stack impede colocá-los no núcleo.

### 5.14 Playwright e UI — ADIAR ou DESCARTAR

**playwright (CLI, Apache-2.0) — DESCARTAR.** Instrui instalar `@playwright/cli`, usa `$CODEX_HOME`, e manda **não** gerar `@playwright/test` salvo pedido. Serve exploração por CLI. O Cursor Code já tem Playwright MCP. Instalar CLI está fora desta fase.

**playwright-skill (utilities) — DESCARTAR.** Setup `npm run setup`, scripts em `/tmp`, browser headed por padrão, execução via `run.js`. Não versiona suíte. Superfície de instalação e de sessão autenticada.

**webapp-testing — ADIAR.** Apache-2.0. Scripts Python Playwright + `with_server.py`. Útil depois, em app local, se o projeto não tiver suíte e2e. Não substitui MCP nem `@playwright/test`. A cópia em `skills/security/` é duplicata e deve ser DESCARTADA. Scripts não executados.

**playwright-e2e-builder — ADIAR.** 21 227 bytes; entrevista; Page Object; auth state; visual regression; CI. Pressupõe Playwright/TypeScript. Entra só quando um projeto real pedir suíte e2e nova. Não instalar Playwright nesta fase.

**playwright-java — DESCARTAR.** Java 17, JUnit 5, Allure. Fora das stacks de exemplo e do núcleo agnóstico.

**qa-test-planner — ADIAR.** 18 921 bytes + árvore 74 490; `trigger: explicit`; planos manuais, Figma MCP, scripts bash interativos. Útil para QA manual de produto, não para o primeiro ciclo do framework.

**Pacote qa-signoff (`qa-plan-tests`, `qa-write-spec`, `qa-write-test-cases`, `qa-review-test-cases`, `qa-write-tests`, `qa-browse-app`, `qa-signoff`) — DESCARTAR** como dependência do Cursor Code. No source tree só há `source.json`. A réplica do dashboard mostra fluxo Playwright, commits automáticos por caso, worktrees, pack pago `qa-signoff-pro` e Kaizero. Apache-2.0, Ivan Rublev. Pesado, acoplado e fora das restrições de instalação.

### 5.15 MCP, hooks e loop — DESCARTAR ou ADIAR

**Três JSON de Playwright MCP — DESCARTAR.** Instalam `@playwright/mcp@0.0.84`, `@executeautomation/playwright-mcp-server@1.0.12` ou `@automatalabs/mcp-server-playwright@1.2.1` via `npx`. O MCP já está configurado. Versões pinadas no catálogo podem divergir da IDE.

**Hook `hooks/testing/test-runner.json` — DESCARTAR.** PostToolUse em Edit dispara `npm test` / `pytest` / `rspec` com `|| true`, o que **engole falha**. Só JS/TS/Python/Ruby. Hooks Claude não são o contrato validado.

**tdd-gate — DESCARTAR.** Script 10 149 bytes; bloqueia edição de produção até um teste falhar; estado em `/tmp`; `.claude/tdd-gate.off`. Impõe TDD universal e depende de hooks Claude + `jq`.

**subagent-report-verify — ADIAR.** Compara “Changed files” do relatório com o git. Ideia útil para evidência de handoff; é hook Claude; não foi executado.

**test-coverage-loop — DESCARTAR.** Meta 90%; `/loop 20m`; referencia `generate-tests` e `test-automator`. Cobertura percentual como condição de parada contradiz esta fase.

**k6-load-testing e setup-load-testing — ADIAR** para a fase de performance.

**mcp-testing-engineer — ADIAR** para fase MCP.

**verification-before-completion —** permanece a recomendação da Fase 0.3.3. O `quality-gate` desta fase consome essa regra; não a duplica como segunda skill de “não mentir sobre verde”.

---

## 6. Matriz comparativa

Legenda de impacto: B baixo, M médio, A alto. Qualitativo.

| Componente | Tipo | Evidência | Stack lock | TDD always-on | Escreve código | Classe |
|---|---|---|---|---|---|---|
| generate-tests | command | fraca (coverage npm) | detecção JS | não | sim | DESCARTAR / ideias ADAPTAR |
| test-driven-development | skill | falha observada + suíte | baixo | sim, no original | sim | ADAPTAR |
| writing-good-tests | referência | mutation check mental | baixo | n/a | n/a | ADAPTAR |
| test-detect | skill | execução do runner | médio (`npx`) | não | gera no modo generate | ADAPTAR |
| test-runner | agent | exit code + relatório | baixo | não | não (diagnóstico) | ADAPTAR |
| test-engineer | agent | thresholds 80% | Node | não | sim | DESCARTAR |
| qa-expert | agent | boa regra anti-invenção | baixo | não | sim | DESCARTAR |
| test-automator (dev-tools) | agent | números de exemplo | baixo | não | sim | DESCARTAR |
| test-generator | agent | plano | baixo | não | não | DESCARTAR |
| playwright-tester | agent | exploração MCP | TS/Playwright | não | sim | DESCARTAR |
| python/js/e2e patterns | skill stub | playbook | sim | parcial | n/a | ADIAR |
| playwright-e2e-builder | skill | suíte versionada | TS/Playwright | não | sim | ADIAR |
| webapp-testing | skill | script ad hoc | Python/Playwright | não | script temporário | ADIAR |
| qa-test-planner | skill | plano manual | Figma opcional | não | docs | ADIAR |
| qa-signoff | stub/pacote | Playwright | sim | não | sim + commit | DESCARTAR |
| tdd-gate | hook | fase red/green | Claude | sim | bloqueia | DESCARTAR |
| test-coverage-loop | loop | meta 90% | baixo | não | sim | DESCARTAR |
| Playwright MCP (IDE) | MCP já presente | snapshot/screenshot | browser | não | não | usar depois, com política |
| verification-before-completion | skill | comando fresco | baixo | não | não | já 0.3.3 |

Aplicabilidade às stacks citadas, sem torná-las obrigatórias:

| Stack | Cobertura no catálogo | Recomendação |
|---|---|---|
| Python / Pytest | `test-detect`, playbook `python-testing-patterns`, `test-fixing` | Detectar `pyproject.toml` / `pytest.ini`; Context7 no projeto alvo |
| FastAPI / SQLAlchemy / Alembic | quase nada específico de teste | Testar contrato HTTP e persistência com a suíte do projeto; não criar skill FastAPI agora |
| PostgreSQL / Redis / Docker Compose | `test-engineer` assume compose de teste | Usar o compose **já existente**; nunca banco de produção |
| TypeScript / Vitest / Jest | commands e playbook JS | Detectar config; preferir script do `package.json` |
| React / Next.js | testing-patterns RN; e2e builder | Adiar skill de UI; MCP só para exploração autorizada |
| Playwright | várias skills, 3 MCPs, agent incompatível | MCP da IDE para exploração; suíte versionada só se o projeto já a tiver ou o usuário pedir |
| LangGraph | ausente no recorte de testes | Testar o grafo com a suíte do projeto |
| REST / webhooks | menções em agents; `api-patterns` da 0.3.2 | Contrato e authn/authz na skill de API + testes de integração do projeto |

---

## 7. Mapa de sobreposição

```
Desenho de cenários
  generate-tests / write-tests / generate-test-cases
  test-generator
  qa-test-planner / qa-write-test-cases
  requirements-clarity (0.3.2)          <-- aceitação já no arquivo da tarefa

TDD
  test-driven-development              <-- único núcleo a adaptar
  tdd-workflow / tdd-orchestrator
  tdd-red / tdd-green / tdd-refactor
  tdd-gate hook

Qualidade do teste
  writing-good-tests                   <-- referência
  test-quality-analyzer
  code-reviewer (0.3.3)                <-- revisão independente do diff, inclusive testes

Detecção e execução
  test-detect
  test-runner                          <-- agent a adaptar
  hook test-runner (engole falha)
  ci-investigator nativo               <-- CI, outra superfície

Falha e regressão
  systematic-debugging (0.3.3)
  test-fixing
  regression-triage
  flaky-test-triage

Conclusão e gate
  verification-before-completion (0.3.3)
  quality-gate (ainda não implementado) <-- consolida evidência
  qa-expert / qa-signoff

UI
  Playwright MCP da IDE
  playwright CLI skill / playwright-skill / webapp-testing
  playwright-e2e-builder / playwright-tester
  cursor-ide-browser                   <-- browser da IDE, distinto do MCP Playwright

Cobertura
  test-coverage / test-coverage-loop / senior-qa coverage_analyzer
  ferramenta do projeto (pytest-cov, c8, etc.)  <-- única fonte numérica

Stack
  python-testing-patterns / javascript-testing-patterns
  playwright-java / k6-load-testing
```

Sobreposição nativa:

| Necessidade | Já existe | Não duplicar com |
|---|---|---|
| Investigar CI vermelho | `ci-investigator` nativo | segundo agent só de CI |
| Revisão de diff | `code-reviewer` candidato; `bugbot` nativo | `qa-expert` revisando PR |
| Docs de API de Pytest/Vitest/Playwright | Context7 | playbooks de 20 KB no núcleo |
| Exploração de UI | Playwright MCP da IDE | instalar outro MCP Playwright do catálogo |
| Isolar pesquisa | `explore` | `test-generator` como explorer |

Divisão proposta:

| Peça | Responsabilidade | Não faz |
|---|---|---|
| Skill de planejamento / `TAREFA_ATUAL.md` | aceitação e plano | suíte de testes |
| Skill de requisitos (0.3.2) | critérios observáveis | implementar teste |
| Skill de testes (nova, sob demanda) | cenários, nível, TDD proporcional, qualidade do teste | instalar framework |
| Skill `test-detect` adaptada | achar e executar suíte existente | gerar teste; `npx` de pacote ausente |
| Agente principal | escrever testes da tarefa | declarar verde sem saída |
| Agent `test-runner` adaptado | executar autorizado, diagnosticar, relatar | editar; skipar; instalar |
| `code-reviewer` (0.3.3) | revisar testes como código no diff | executar a suíte no lugar do runner |
| `systematic-debugging` (0.3.3) | causa raiz | triagem de flake como produto |
| `quality-gate` | consolidar evidências e veredito | escrever teste; inventar cobertura |
| Playwright MCP | exploração e checagem assistida | substituir suíte versionada |
| `architect-reviewer` | desenho | estratégia de teste completa |

---

## 8. Riscos e incompatibilidades

1. **Cópia literal de commands.** `$ARGUMENTS`, `` !`cmd` ``, `@arquivo`, `allowed-tools` Claude. Não validados nesta IDE.
2. **TDD universal.** A skill obra/superpowers e o `tdd-gate` bloqueiam ou mandam apagar código em typo, exploração e UI. Contradiz a seção 6 da tarefa.
3. **Meta percentual.** 80% em `generate-tests` e `test-engineer`; 90% no loop e no exemplo de `qa-expert`. Cobertura alta com assertion fraca não protege regressão.
4. **Detecção enviesada.** `generate-tests` olha Jest/Vitest primeiro. `test-detect` usa first-match e `npx`, que pode instalar.
5. **Hook que engole falha.** `npm test ... || true` transforma vermelho em silêncio.
6. **Agents que escrevem e “garantem qualidade”.** `qa-expert`, `test-engineer`, `test-automator` têm Write/Edit. Autoria e veredito independente ficam na mesma sessão.
7. **Allowlist não validada.** `test-runner` declara não editar; sem teste empírico de `tools`/`disallowedTools`, isso é instrução, não isolamento.
8. **`mcpInheritance` default `all`.** Documentado na CLI. Um subagent pode herdar Playwright MCP e outras tools do pai. Não observado nesta IDE.
9. **Descriptions infladas.** `qa-expert` e `test-runner` gastam contexto na lista de delegação.
10. **Colisão `test-automator`.** Dois agents com o mesmo `name`.
11. **Métricas fictícias.** Template “842 tests, 83% coverage” em `test-automator`.
12. **Instalação.** Commands de mutation, property, e2e, load, visual e o command `webapp-testing` instalam ferramentas. Playwright CLI skill também.
13. **Playwright MCP como suíte.** Snapshot ou clique bem-sucedido não é teste versionado, repetível nem independente de sessão.
14. **Sessão autenticada e dados reais.** MCP e browser da IDE podem alcançar ambiente logado, produção ou ação com efeito externo (pagamento, e-mail, delete).
15. **Afrouxar teste para ficar verde.** `test-fixing` não traz a trava explícita de `test-runner`.
16. **Banco de produção.** Nenhum componente bom autoriza isso; `writing-good-tests` proíbe. A política do Cursor Code deve repetir a proibição.
17. **Scripts não executados.** `senior-qa`, `with_server.py`, `playwright_cli.sh`, `generate_test_cases.sh`, `tdd-gate.sh`.
18. **Licenças mistas.** MIT, Apache-2.0 (Playwright CLI, webapp-testing, qa-signoff).
19. **Duplicata `webapp-testing`.** `development/` e `security/`.
20. **Fases futuras.** Load, k6, visual regression de produto e pentest de API não entram neste núcleo.
21. **`npx playwright test` sem config.** Pode falhar ou pedir download de browsers. Só executar o que o projeto já define.

---

## 9. Componentes recomendados

Nada será copiado nesta fase.

Depois da aprovação, adaptar **conhecimento** e **um** agent:

1. **Skill de engenharia de testes** — cenários a partir da aceitação; sucesso/falha/borda/invariante; escolha de nível; TDD só quando couber; qualidade do teste (núcleo `writing-good-tests`); bug reproduzido por teste quando viável. Sem percentual universal. Sem instalar runner.
2. **Referência curta de qualidade de teste** — extraída de `writing-good-tests.md`, leitura só ao escrever ou alterar teste. Crédito MIT / Jesse Vincent se o texto for reutilizado.
3. **Skill de detecção e execução** — núcleo `test-detect`, reescrito: scripts e configs do projeto; listar suítes; executar o comando existente; registrar não executado; nunca `npx` para obter ferramenta ausente.
4. **Agent `test-runner`** — description curta; diagnóstico sem edição; relatório da seção 14; acionamento proporcional.
5. **Trechos de flaky e regression** — entram na skill de debugging já recomendada na 0.3.3 ou num anexo curto da skill de testes. Sem 20/50 reruns obrigatórios; repetir o suficiente para evidência, com teto razoável e registro.

Não recomendar: segundo agent de QA, geração automática irrestrita, TDD always-on, loop de cobertura, instalação de Playwright/Pytest/Jest, pacote qa-signoff.

`quality-gate` permanece skill futura de consolidação, não um componente encontrado neste catálogo com esse nome.

---

## 10. Estratégia de testes

Proporcional à complexidade e ao risco. Independente de stack. Sem meta universal de cobertura.

### 10.1 Níveis

| Nível | Quando usar | O que prova | O que não prova |
|---|---|---|---|
| Unidade | regra isolada, função pura, invariante local | comportamento da unidade com dublês só na fronteira lenta/externa | integração real, contrato HTTP, UI |
| Integração | API, banco, fila, Redis, filesystem, SQLAlchemy/ORM do projeto | persistência, transação, erro de infra, authz no endpoint | jornada completa de UI |
| Contrato | API pública, webhook, evento, cliente de terceiro | request/response, códigos, campos obrigatórios, compatibilidade | detalhe interno do handler |
| Ponta a ponta | jornada crítica de usuário | o sistema implantável cumpre o fluxo | cada borda de unidade |
| Regressão | bug corrigido | o defeito não volta | cobertura geral do módulo |

Poucos e2e. Muitas unidades só quando a unidade tem comportamento. Integração quando o risco está na fronteira (banco, auth, contrato).

### 10.2 TDD proporcional

Usar teste que falha primeiro quando:

- o comportamento está bem definido na aceitação;
- há bug reproduzível;
- a mudança altera regra, contrato, persistência ou authn/authz.

Não impor TDD quando:

- alteração trivial (typo, comentário, formatação);
- exploração / spike (descartar o código exploratório antes de consolidar, se a skill TDD for aplicada depois);
- mudança exclusivamente visual;
- configuração sem comportamento novo.

Testes depois da implementação são aceitáveis para legado sem costura, spike recém-encerrado e caracterização. Nesse caso o teste ainda precisa falhar se a implementação for mutada de forma realista; teste que passa com o código apagado não serve.

### 10.3 Cobertura versus qualidade

- Cobertura de linha/ramo é **medida da ferramenta do projeto**, quando ela existir.
- Qualidade é: o teste falha quando o comportamento quebra; a expectativa é independente; o nível está certo; o teste é isolado e determinístico.
- Não estabelecer 80%, 90% ou qualquer piso universal.
- Se o projeto já tiver threshold próprio, reportar o número da ferramenta e o threshold do projeto. Não inventar threshold.

### 10.4 Dados, tempo, ordem, ambiente

- Cada teste prepara e limpa o próprio estado.
- Relógio controlado quando a regra depende de data.
- Sem dependência de ordem, salvo suíte que documente ordem e o runner a garanta.
- Sem serviço externo indisponível: dublê na fronteira, ou marcar integração como não executada.
- Sem banco ou serviço de produção.
- Sem dado compartilhado mutável entre testes.

### 10.5 Authn, authz, concorrência, idempotência

Quando a tarefa tocar esses temas (critérios da 0.3.2):

- authn: anônimo, credencial inválida, credencial válida;
- authz: mesmo recurso, outro sujeito, papel insuficiente;
- idempotência: repetir mutação retentável e observar o mesmo efeito;
- concorrência: só se a mudança introduzir corrida, fila ou lock; teste determinístico ou registro de limitação.

Segurança ofensiva profunda fica para a fase de segurança. Aqui entra o teste funcional de controle de acesso.

### 10.6 Detecção no projeto alvo

Ordem sugerida, sem instalar:

1. Scripts: `package.json` (`test`, `test:unit`, `test:e2e`), `Makefile`, `tox.ini`, `pyproject.toml`, `Cargo.toml`, `go.mod`, CI.
2. Configs: `pytest.ini`, `vitest.config.*`, `jest.config.*`, `playwright.config.*`, `conftest.py`.
3. Convenção de arquivos de teste já usada no repositório.
4. Se nada existir: declarar suíte ausente. Não criar Pytest/Jest/Playwright sem pedido explícito.

---

## 11. Critérios de seleção e acionamento

A skill de testes e o `test-runner` **não** disparam em toda tarefa.

### 11.1 Sem skill de testes e sem subagent

- Typo, comentário, formatação.
- Documentação que não altera comportamento.
- Mudança só visual, sem regra nova.

Autocheck: diff + ferramentas já existentes, se a mudança puder afetar build.

### 11.2 Skill de testes, agente principal, sem subagent

- Feature ou bug com comportamento definido, impacto local.
- Unidade ou integração pequena, suíte do projeto conhecida.
- TDD proporcional ou teste de regressão do bug.

### 11.3 Acionar `test-runner`

Qualquer um:

- o usuário pede execução ou diagnóstico da suíte;
- a tarefa é de risco médio/alto (contrato, persistência, authn/authz, concorrência, integração externa);
- a suíte falhou e a causa não é óbvia;
- há suspeita de flake;
- o `quality-gate` precisa de execução independente da autoria.

Não acionar só porque “Use PROACTIVELY” após qualquer feature. Em tarefa local com suíte rápida, o agente principal pode executar e registrar.

### 11.4 Relação com revisão de código e arquitetura

- Arquitetura: antes de implementar, critério 0.3.2.
- Testes: cenários alinhados à aceitação; execução conforme risco.
- Código: depois do diff, critério 0.3.3. O reviewer aponta teste tautológico, assertion frouxa ou ausência óbvia de regressão no caminho novo. Não substitui a saída do runner.

### 11.5 Aprovação humana

Pedir aprovação antes de:

- instalar framework ou browsers;
- rodar e2e contra ambiente compartilhado ou autenticado;
- usar dado real;
- aceitar suíte vermelha ou não executada como “concluído”;
- skipar, quarentenar ou afrouxar teste.

---

## 12. Proposta de integração com quality-gate

Nada disto será implementado agora. `quality-gate` ainda não existe.

```
Tarefa termina implementação
  skill test-detect: quais suítes o projeto já tem?
  executar o subconjunto proporcional (principal ou test-runner)
  registrar evidência (seção 14)

quality-gate (skill sob demanda, ou passo obrigatório antes de “concluído”)
  lê evidências de:
    lint/tipos (0.3.3), se o projeto tiver
    testes (esta fase)
    revisão, se o critério 0.3.3 disparou
  NÃO reexecuta por padrão se a evidência for fresca e completa
  NÃO escreve teste
  NÃO interpreta ausência de suíte como aprovação
  veredito:
    aprovado     = comandos exigidos rodaram e passaram
    reprovado    = algum comando exigido falhou
    incompleto   = exigido e não executado, ou evidência insuficiente
    não aplicável = a tarefa não exigia aquela suíte (ex.: só docs)

Pai
  só declara concluído se quality-gate = aprovado
    ou se o usuário aceitar explicitamente incompleto/reprovado
  limitações e testes ignorados entram no arquivo da tarefa
```

Fronteiras:

| quality-gate faz | quality-gate não faz |
|---|---|
| consolidar comandos, exits, falhas, skips, limitações | desenhar cenários |
| distinguir aprovado / reprovado / não executado | corrigir código |
| recusar sucesso sem evidência | impor cobertura percentual |
| apontar suíte exigida e ausente | instalar ferramenta |
| encaminhar falha ao debugging / test-runner | auditoria de segurança ou performance |

`verification-before-completion` (0.3.3) continua sendo a regra geral de evidência. `quality-gate` é o consolidador quando houver mais de uma fonte (lint + testes + revisão). Evitar três textos always-on com a mesma regra: uma frase em `AGENTS.md`, skill de verificação, skill de gate.

Hooks Claude (`tdd-gate`, `test-runner` PostToolUse) não entram. Enforcement, se um dia existir, será script revisado em `scripts/`, não hook de outro produto.

---

## 13. Proposta de utilização do Playwright MCP

O MCP já está configurado. Esta fase não o utilizou.

### 13.1 Quatro usos distintos

| Uso | Ferramenta | Versionado? | Serve como prova de regressão? |
|---|---|---|---|
| Exploração interativa | Playwright MCP | não | não |
| Validação funcional assistida | Playwright MCP + registro do que foi observado | não, salvo transcrição na evidência da tarefa | só como evidência pontual daquela sessão |
| Validação visual | screenshot MCP ou da IDE | não, salvo baseline versionada do projeto | não substitui diff visual do projeto |
| E2E automatizado | suíte do repositório (`playwright test` ou equivalente) | sim | sim, se executada e verde |

Uma interação MCP bem-sucedida **não** substitui a suíte. No máximo complementa: “nesta sessão, o fluxo X mostrou Y”.

### 13.2 Quando usar o MCP

- Entender UI existente antes de escrever teste versionado.
- Reproduzir bug visual ou de fluxo, com URL local ou ambiente de teste autorizado.
- Confirmar seletor acessível (`getByRole`) antes de gravar o teste no repositório.

### 13.3 Quando não usar

- Como único gate de conclusão de feature de UI.
- Contra produção, salvo pedido explícito e ambiente autorizado.
- Com credencial real de usuário final.
- Para ação com efeito externo (pagamento, envio, exclusão) sem aprovação.
- Em paralelo com instalação de outro MCP Playwright do catálogo.

### 13.4 Riscos

- Cookies e storage de sessão autenticada.
- Dados reais na página.
- Clique em ação destrutiva.
- Confundir `cursor-ide-browser` com `user-Playwright`: são superfícies diferentes; a política de evidência vale para as duas.
- Herança MCP pelo subagent (`mcpInheritance` default `all` na CLI, não validado na IDE). O `test-runner` de suíte de unidade/API **não** precisa de browser. Browser só quando a tarefa for de UI e o uso estiver autorizado.

### 13.5 Relação com skills do catálogo

Não adotar `playwright` CLI, `playwright-skill` nem `playwright-tester`. `playwright-e2e-builder` e `webapp-testing` ficam adiados para quando um projeto pedir suíte ou script local. A skill futura de UI, se existir, deve mandar: explorar com MCP se autorizado; gravar teste no repositório se a jornada for crítica; executar a suíte versionada; registrar evidência.

---

## 14. Política de evidências

Todo registro de teste contém, no mínimo:

| Campo | Conteúdo |
|---|---|
| Quando | data/hora da execução |
| Onde | diretório e, se útil, commit ou working tree sujo |
| Comando | linha completa, como executada |
| Escopo | suíte inteira, arquivo, marcador, e2e, etc. |
| Exit code | número; prevalece sobre texto parseado |
| Resultado | aprovado / reprovado / erro de ambiente / não executado |
| Contagens | total, passou, falhou, ignorado/skipped, todo — só se a ferramenta as emitir |
| Falhas | nome, arquivo, mensagem curta |
| Ignorados | lista ou contagem + motivo se conhecido |
| Não executados | suítes existentes que o risco não exigiu, ou que faltou ambiente |
| Limitações | serviço ausente, flake suspeito, MCP pontual, cobertura não medida |
| Artefatos | caminho de relatório da ferramenta, se houver |

Regras:

1. **Aprovado** só com comando executado, exit 0 e leitura da saída.
2. **Reprovado** com exit ≠ 0 ou falha explícita. Não maquiar.
3. **Não executado** é estado próprio. Não equivale a aprovado.
4. **Ignorado/skipped** aparece no relatório. Skip novo para obter verde é incidente, não sucesso.
5. Teste não rodado por falta de dependência: não executado + limitação. Não instalar em silêncio.
6. Cobertura só com relatório da ferramenta. Sem ferramenta: “cobertura não medida”.
7. Exploração MCP: registrar URL (sem segredo), o que foi observado e que isso não é suíte.
8. Proibido: declarar “testes passam” sem comando nesta tarefa; alterar assertion só para verde; apagar teste que falha; usar produção.
9. Destino: seção de evidências em `docs/trabalho/TAREFA_ATUAL.md` (quando esse arquivo existir). Handoff cita o veredito, sem recopiar o log inteiro.
10. `quality-gate` lê esse registro. Log bruto pode ficar em artefato local não versionado se for grande; o arquivo da tarefa guarda o resumo verificável (comando, exit, contagens, falhas).

Estados finais permitidos na conclusão da tarefa:

- **aprovado** — exigido, executado, passou;
- **reprovado** — executado, falhou;
- **incompleto** — exigido, não executado ou evidência insuficiente;
- **não aplicável** — a tarefa não exigia aquela verificação.

---

## 15. Ordem sugerida de implementação

Somente após aprovação humana. A Fase 0.3.5 não começa agora.

1. Frase curta em `AGENTS.md` (quando essa fase chegar): evidência de teste; não executado ≠ aprovado; não instalar framework; TDD proporcional.
2. Adaptar detecção/execução das suítes já configuradas (skill mínima, alinhada à detecção de lint da 0.3.3).
3. Adaptar a skill de engenharia de testes + referência de qualidade (`writing-good-tests`), com TDD proporcional e crédito MIT.
4. Adaptar `test-runner` e **testar na IDE** se `tools` / `disallowedTools` impedem escrita. Description curta.
5. Integrar o registro de evidências ao `quality-gate`, junto com lint/tipos da 0.3.3.
6. Documentar a política Playwright MCP (seção 13) numa skill futura de UI, só quando houver tarefa de interface.
7. Exercitar o fluxo numa tarefa com comportamento definido e numa tarefa trivial; confirmar que a trivial não dispara TDD nem `test-runner`.
8. Só então reavaliar playbooks de stack, `playwright-e2e-builder`, mutação e propriedade, se um projeto real já tiver essas ferramentas.
9. Manter descartados: commands Claude, hooks, loop de 90%, agents com métricas fictícias, pacote qa-signoff, MCP Playwright extra.

A ordem pressupõe planejamento, arquivo de tarefa, verificação da 0.3.3 e critérios de risco da 0.3.2 aprovados.

---

## 16. Limitações da auditoria

1. A CLI `grok` continua ausente. Allowlist de tools, `permissionMode` e `mcpInheritance` não foram revalidados nesta IDE.
2. Context7 descreve principalmente a CLI. Rules `.mdc` e agents `.cursor/agents/` vêm da Fase 0.2.
3. Scripts, commands, hooks e suítes externas não foram executados.
4. O navegador e o Playwright MCP não foram usados, por restrição desta fase.
5. A busca foi seletiva. Componentes de teste com nomes opacos podem ter ficado de fora.
6. Bytes não são tokens.
7. O pacote `qa-*` não tem `SKILL.md` em `cli-tool/components/`. O texto de `qa-write-tests` veio da réplica do dashboard, no mesmo repositório.
8. Não há componente maduro de contract testing no recorte; a lacuna ficou registrada, não preenchida por invenção.
9. `ci-investigator`, `bugbot` e `security-review` nativos não foram invocados.
10. Aplicabilidade a FastAPI, SQLAlchemy, Alembic, Redis, Next.js, LangGraph e webhooks foi avaliada por existência e acoplamento, não por execução nessas stacks.
11. Esta auditoria não mede qualidade empírica das skills em sessão real.

---

## Encerramento

A Fase 0.3.4 está concluída no nível de auditoria. Nenhum componente foi instalado. Nenhum teste foi executado. A Fase 0.3.5 não foi iniciada. Aguardo aprovação.
