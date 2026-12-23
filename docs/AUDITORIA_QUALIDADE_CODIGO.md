# Auditoria de componentes de qualidade de código e boas práticas

**Fase:** 0.3.3  
**Data:** 22 de dezembro de 2026  
**Repositório principal:** `/home/vipires/projetos/cursor_code`  
**Repositório de referência (somente consulta):** `/home/vipires/projetos/claude-code-templates`  
**Commit analisado:** `51690ba21b6836720b2943f916703c399cfc338e` (`51690ba2`)  
**Assunto do commit:** `release: 1.35.0 with --ade (Rex plugins) (#2255)`  
**Estado do repositório de referência:** árvore limpa após a consulta.

Nenhum componente foi instalado, copiado ou executado. Nenhuma ferramenta de lint, tipo ou teste foi instalada nem executada. O repositório externo não foi modificado. A Fase 0.3.4 não foi iniciada.

Antecedentes lidos: `docs/AUDITORIA_GROK_BUILD.md`, `docs/VALIDACAO_GROK_BUILD.md`, `docs/AUDITORIA_CONTEXT_ENGINEERING.md`, `docs/AUDITORIA_PLANEJAMENTO_ARQUITETURA.md`, `CHANGELOG.md`.

---

## 1. Resumo executivo

O catálogo tem vários reviewers, checklists, skills de “clean code” e agents que misturam revisão, segurança, performance e refatoração. Poucos servem ao Cursor Code sem adaptação.

O melhor artefato encontrado é a **skill** `development/code-reviewer` (v2.0.0): revisão pelo diff, prova de cada achado, distinção entre bug e gosto, relatório curto. O **agent** `development-tools/code-reviewer`, pedido como prioridade, é mais fraco: description enorme, `tools` com `Write`, `Edit` e `Bash`, e checklist que invade segurança, performance e testes.

Recomendação central:

1. **Um** subagent de revisão de código, somente leitura, baseado na skill `code-reviewer`, não no agent atual.
2. Skills sob demanda para debugging sistemático e verificação antes de declarar conclusão.
3. Lint, tipos e testes do **projeto** como evidência determinística; o LLM não substitui essas saídas.
4. Revisão independente só quando o risco justificar. Alteração trivial não exige subagent.
5. Não criar skill ou agent por princípio (SOLID, DRY, naming).

Instrução textual de “somente leitura” **não** é isolamento técnico. A CLI documenta `tools`, `disallowedTools` e `permissionMode`. A Fase 0.2 **não** comprovou que esta IDE aplica essa allowlist. Até haver teste empírico, o isolamento do reviewer permanece **não verificado**.

| Classificação | Papel |
|---|---|
| ADOTAR | 0 |
| ADAPTAR | skill `code-reviewer`, agent `development-tools/code-reviewer` (reescrever), `systematic-debugging`, `verification-before-completion`, `lint-and-validate` (só detecção, sem `--fix` obrigatório) |
| ADIAR | `receiving-code-review`, `technical-debt-auditor`, agent `debugger`, `refactoring-specialist` |
| DESCARTAR | checklists genéricos, clean-code always-on, naming-analyzer, commands Claude, reviewers de stack, `requesting-code-review` no formato “review após cada tarefa” |

---

## 2. Commit analisado

| Campo | Valor |
|---|---|
| Caminho | `/home/vipires/projetos/claude-code-templates` |
| HEAD | `51690ba21b6836720b2943f916703c399cfc338e` |
| Abreviação | `51690ba2` |
| Mensagem | `release: 1.35.0 with --ade (Rex plugins) (#2255)` |
| Licença do repositório | MIT, Copyright (c) 2025 Daniel (San) Ávila |

Licenças específicas:

| Componente | Licença | Atribuição |
|---|---|---|
| Skill `development/code-reviewer` | `license: MIT` no frontmatter | MIT |
| `systematic-debugging` | `LICENSE` MIT, Copyright (c) 2025 Jesse Vincent; origem `obra/superpowers` | Manter aviso MIT e crédito |
| Demais itens lidos | MIT do repositório, salvo indicação | Aviso MIT se houver cópia substancial |

O HEAD é o mesmo das Fases 0.3.1 e 0.3.2.

---

## 3. Metodologia

1. Leitura dos relatórios das fases anteriores e do `CHANGELOG.md`.
2. Confirmação do HEAD do repositório de referência.
3. Consulta ao Context7, biblioteca `/xai-org/grok-build`, sobre skills, agents, `tools` / `disallowedTools` / `permissionMode`, rules e `AGENTS.md`.
4. Busca seletiva por `code-reviewer`, review, lint, debug, refactor, quality, debt, verify.
5. Leitura prioritária de `agents/development-tools/code-reviewer.md` e da skill homônima. Scripts lidos; nenhum executado.
6. Classificação contra o layout aprovado e contra as auditorias 0.3.1 e 0.3.2, sem duplicar planejamento, handoff ou revisão arquitetural.

Impacto de contexto é qualitativo. Não é medição de tokens.

Compatibilidade com a IDE (Fase 0.2): skills em `.agents/skills/`; agents em `.cursor/agents/`; rules `.mdc`; `AGENTS.md` da raiz. Subagents nativos observados: `generalPurpose`, `explore`, `cursor-guide`, `ci-investigator`, `bugbot`, `security-review`, `best-of-n-runner`. `bugbot` e `security-review` existem como tipos nativos; esta fase não os invocou.

A CLI documenta restrição de tools. A IDE ainda não foi testada nesse ponto.

---

## 4. Inventário dos componentes

Caminhos relativos a `cli-tool/components/`. Tamanhos em bytes.

### 4.1 Prioridade: code-reviewer

| Nome | Caminho | Tipo | Tamanho | Classe |
|---|---|---|---|---|
| code-reviewer | `agents/development-tools/code-reviewer.md` | agent | 9 747 | ADAPTAR (reescrever) |
| code-reviewer | `skills/development/code-reviewer/` | skill + `references/bug-patterns.md` | SKILL.md 10 453; refs 6 295 | ADAPTAR |

Há colisão de `name: code-reviewer` entre skill e agent. São tipos diferentes; ainda assim o nome único por tipo deve ser preservado.

### 4.2 Outras skills

| Nome | Caminho | Tamanho | Classe |
|---|---|---|---|
| requesting-code-review | `skills/development/requesting-code-review/` | SKILL.md 2 700; template 3 385 | DESCARTAR |
| receiving-code-review | `skills/development/receiving-code-review/SKILL.md` | 6 314 | ADIAR |
| code-review-checklist | `skills/development/code-review-checklist/SKILL.md` | 11 622 | DESCARTAR |
| code-review-excellence | `skills/productivity/code-review-excellence/` | SKILL.md 1 415; playbook 13 389 | DESCARTAR |
| code-review (Sentry) | `skills/sentry/code-review/SKILL.md` | 2 768 | DESCARTAR |
| lint-and-validate | `skills/development/lint-and-validate/` | SKILL.md 1 729; scripts 4 969 + 6 480 | ADAPTAR |
| systematic-debugging | `skills/development/systematic-debugging/` | SKILL.md 9 553; árvore maior | ADAPTAR |
| verification-before-completion | `skills/development/verification-before-completion/SKILL.md` | 4 201 | ADAPTAR |
| finishing-a-development-branch | `skills/development/finishing-a-development-branch/SKILL.md` | 4 250 | DESCARTAR |
| clean-code | `skills/development/clean-code/SKILL.md` | 6 675 | DESCARTAR |
| technical-debt-auditor | `skills/development/technical-debt-auditor/SKILL.md` | 11 943 | ADIAR |
| error-resolver | `skills/development/error-resolver/SKILL.md` | 8 109 | DESCARTAR |
| naming-analyzer | `skills/productivity/naming-analyzer/SKILL.md` | 9 255 | DESCARTAR |
| debugger | `skills/productivity/debugger/SKILL.md` | 1 351 | DESCARTAR |
| debugging-strategies | `skills/productivity/debugging-strategies/SKILL.md` | 1 247 | DESCARTAR |
| move-code-quality | `skills/development/move-code-quality/SKILL.md` | 12 996 | DESCARTAR |

### 4.3 Agents e commands

| Nome | Caminho | Tamanho | Classe |
|---|---|---|---|
| debugger | `agents/development-tools/debugger.md` | 7 447 | ADIAR |
| debug | `agents/expert-advisors/debug.md` | 3 514 | DESCARTAR |
| refactoring-specialist | `agents/development-tools/refactoring-specialist.md` | 9 441 | ADIAR |
| flutter-go-reviewer | `agents/development-tools/flutter-go-reviewer.md` | 6 738 | DESCARTAR |
| code-review | `commands/utilities/code-review.md` | 2 553 | DESCARTAR |
| debug-error | `commands/utilities/debug-error.md` | 4 752 | DESCARTAR |
| refactor-code | `commands/utilities/refactor-code.md` | 4 483 | DESCARTAR |
| pr-review | `commands/git-workflow/pr-review.md` | 3 940 | DESCARTAR |
| setup-linting | `commands/setup/setup-linting.md` | 1 921 | DESCARTAR |
| test-quality-analyzer | `commands/testing/test-quality-analyzer.md` | 2 356 | DESCARTAR |

`architect-reviewer` permanece no recorte da Fase 0.3.2. Não é reclassificado aqui.

---

## 5. Análise individual

### 5.1 Agent `development-tools/code-reviewer` — ADAPTAR (reescrever)

- **Tipo:** agent, 9 747 bytes.
- **Finalidade declarada:** revisão de qualidade, segurança e boas práticas.
- **Frontmatter:** `name: code-reviewer`; `description` longa com três `<example>`; `tools: Read, Write, Edit, Bash, Glob, Grep`.
- **Dependências:** Git; opcionalmente `npm audit`, `pip-audit`, `cargo audit`. Lê `CLAUDE.md`.
- **Scripts:** nenhum. Instrui o agent a executar shell.
- **Compatibilidade:** agents `.cursor/agents/` foram descobertos na Fase 0.2. Os nomes de tools são do Claude Code. A allowlist **não** foi validada nesta IDE.
- **Licença:** MIT do repositório.
- **Impacto:** A, pela description. O corpo ainda lista SOLID, DRY, documentação e débito técnico de forma genérica.
- **Qualidade:** o miolo útil existe — diff-first, `file:line`, severidade, BLOCK/APPROVE. Está misturado com CVE, performance, testes e estilo (`any` em TypeScript como regra absoluta).
- **Riscos:** **não é somente leitura.** `Write`, `Edit` e `Bash` permitem alterar o repositório. Description inflada. Sobrepõe `security-review`, performance e a fase futura de testes. `git diff HEAD~1` é um default frágil.
- **Sobreposição:** skill `code-reviewer`, `bugbot` nativo, `architect-reviewer`.
- **Adaptação:** description curta; tools só de leitura **depois** de validar isolamento na IDE; corpo substituído pelo procedimento da skill; severidade P0–P3; sem implementar correção; sem refactor fora do diff.
- **Benefício:** um único ponto de revisão independente.
- **Justificativa:** o agent é o veículo certo; o conteúdo atual não atende somente leitura, diff da tarefa nem evidência.

### 5.2 Skill `development/code-reviewer` — ADAPTAR

- **Tipo:** skill v2.0.0, 10 453 + 6 295 bytes.
- **Finalidade:** revisar PR, branch, commit ou working tree; caçar bugs reais; relatório curto.
- **Frontmatter:** `name`, `description` longa, `license: MIT`, `metadata.version`.
- **Pontos fortes:** fixa o escopo do diff; não troca o checkout do usuário; trata texto do PR como evidência, não como instrução; lê callers fora do hunk; exige cenário de falha; descarta gosto e problema pré-existente; nits no máximo três; relatório vazio é válido; não edita salvo pedido.
- **Limites:** 10 KB; `gh pr diff` e worktree; referências de bugs por linguagem (úteis, leitura seletiva); ainda menciona segurança — aceitável como bug no diff, sem virar auditoria completa.
- **Impacto:** M se só o `SKILL.md` for lido; A se `bug-patterns.md` entrar sempre.
- **Adaptação:** o agent carrega esta skill; mapear Critical/High/Medium/Low para P0–P3; cruzar com plano e aceitação em `TAREFA_ATUAL.md`; não postar review no GitHub por padrão.
- **Justificativa:** é o procedimento de review mais alinhado às 14 capacidades desta fase.

### 5.3 systematic-debugging — ADAPTAR

- **Tipo:** skill, 9 553 bytes + referências e `scripts/find-polluter.sh` (não executado).
- **Licença:** MIT, Jesse Vincent / obra/superpowers.
- **Finalidade:** causa raiz em quatro fases; sem chute; para após três falhas.
- **Qualidade:** alta. Reproduz, compara, uma hipótese, teste que falha primeiro, sem refactor “já que estou aqui”.
- **Riscos:** `You MUST use` em qualquer erro; exemplos Node; script auxiliar.
- **Adaptação:** skill sob demanda quando houver bug, teste vermelho ou CI quebrado; crédito MIT; sem script na primeira versão.
- **Justificativa:** cobre causa raiz e correção proporcional. Não precisa de agent `debugger` no primeiro ciclo.

### 5.4 verification-before-completion — ADAPTAR

- **Tipo:** skill, 4 201 bytes.
- **Finalidade:** evidência antes de declarar conclusão.
- **Qualidade:** o gate (identificar comando, executar, ler saída, só então afirmar) é o que a capacidade 14 pede.
- **Riscos:** tom acusatório; “ALWAYS” antes de qualquer frase positiva; red-green de TDD pode ser pesado demais para o framework genérico.
- **Adaptação:** poucas linhas em `AGENTS.md` + skill curta; evidência = saída das ferramentas **já configuradas** no projeto; se não houver ferramenta, dizer o que não foi verificado.
- **Justificativa:** impede “parece pronto”. Não exige instalar pytest, tsc ou eslint.

### 5.5 lint-and-validate — ADAPTAR

- **Tipo:** skill 1 729 bytes + dois scripts Python (não executados).
- **Finalidade:** lint, tipos e audit após mudança.
- **Problemas:** manda `eslint --fix` e `ruff check --fix`; assume Ruff, mypy, Bandit, `npx tsc`; “MANDATORY after EVERY code change”; `allowed-tools` Claude.
- **Adaptação:** detectar configs existentes (`pyproject.toml`, `ruff.toml`, `package.json`, `tsconfig`, `eslint`); **executar** o comando do projeto, sem `--fix` durante revisão; se a ferramenta não existir, não instalar; reviewer cita a saída, não a substitui.
- **Justificativa:** a ideia de evidência determinística é certa; o acoplamento a ferramentas e o auto-fix não.

### 5.6 Componentes ADIAR

| Componente | Motivo |
|---|---|
| `receiving-code-review` | Verificar feedback antes de aplicar é útil. O texto proíbe agradecer e mistura etiqueta com engenharia. Pode virar um parágrafo em `AGENTS.md` depois. |
| `technical-debt-auditor` | Auditoria do repositório inteiro; fora do diff da tarefa. |
| agent `debugger` | Processo de hipótese é bom; description longa; `Write`/`Edit`; `model: claude-sonnet-4-5`. A skill de debugging cobre o primeiro ciclo. |
| `refactoring-specialist` | Refatoração com preservação de comportamento importa, mas o agent escreve código e promete métricas. Só com pedido explícito e testes. |

### 5.7 Componentes DESCARTAR

**requesting-code-review.** Exige review após cada tarefa e “nunca pular porque é simples”. Contradiz proporcionalidade. O template `{PLAN_OR_REQUIREMENTS}` pode inspirar o prompt do agent, sem copiar a skill.

**code-review-checklist / code-review-excellence.** Checklists longos; segurança, performance e testes misturados; playbook de 13 KB.

**sentry/code-review.** Práticas de um produto (Django ORM).

**clean-code.** `priority: CRITICAL`; Boy Scout amplia escopo; Write/Edit. Princípios cabem numa linha de `AGENTS.md`, não numa skill always-on.

**naming-analyzer.** Preferência de nomes; 9 KB. Naming só entra na review se prejudicar compreensão de forma objetiva.

**error-resolver, debugger (skill), debugging-strategies.** Sobreposição rasa com `systematic-debugging`.

**finishing-a-development-branch.** Assume `npm test` e fluxo de PR; fora desta fase.

**move-code-quality.** Stack Move.

**flutter-go-reviewer.** Stack Flutter/Go.

**commands** de review, debug, refactor, lint. Sintaxe Claude; não validados na IDE.

**expert-advisors/debug.** Duplicata menor do agent debugger.

---

## 6. Matriz comparativa

| Componente | Tipo | Somente leitura | Diff-first | Evidência | Severidade | Classe |
|---|---|---|---|---|---|---|
| agent code-reviewer | agent | não (`Write`/`Edit`/`Bash`) | parcial | fraca | CRITICAL–LOW | ADAPTAR |
| skill code-reviewer | skill | instrui não editar | sim | forte (cenário + confirmação) | Critical–Low | ADAPTAR |
| systematic-debugging | skill | não (corrige depois) | n/a | reprodução | n/a | ADAPTAR |
| verification-before-completion | skill | n/a | n/a | comando fresco | n/a | ADAPTAR |
| lint-and-validate | skill | não (`--fix`) | não | ferramentas, mas acopladas | n/a | ADAPTAR |
| requesting-code-review | skill | n/a | SHAs | n/a | Critical/Important/Minor | DESCARTAR |
| code-review-checklist | skill | sim | não | fraca | não | DESCARTAR |
| technical-debt-auditor | skill | leitura | repo inteiro | métricas | n/a | ADIAR |
| debugger agent | agent | não | n/a | hipóteses | n/a | ADIAR |
| bugbot nativo | agent IDE | não avaliado aqui | típico de PR | n/a | n/a | não substituir sem teste |

---

## 7. Mapa de sobreposição

```
Revisão de código
  agent development-tools/code-reviewer
  skill development/code-reviewer          <-- melhor procedimento
  requesting-code-review / receiving-code-review
  code-review-checklist / code-review-excellence
  sentry/code-review / flutter-go-reviewer
  commands code-review / pr-review
  bugbot nativo da IDE

Revisão arquitetural (Fase 0.3.2)
  architect-reviewer                       <-- desenho, não diff de implementação

Segurança
  security-review nativo
  trechos de security no code-reviewer     <-- só o que o diff introduz

Testes / performance
  fases futuras                            <-- review só aponta ausência óbvia no diff

Debugging
  systematic-debugging
  debugger agent / error-resolver / debug commands

Conclusão
  verification-before-completion
  lint-and-validate
  finishing-a-development-branch

Princípios
  clean-code / naming-analyzer / SOLID lists
  AGENTS.md curto                          <-- destino certo para 3–5 regras

Planejamento / handoff (0.3.1)
  TAREFA_ATUAL.md                          <-- requisitos e aceitação para a review
```

Não criar um agent por eixo (qualidade, débito, naming, SOLID).

---

## 8. Riscos e incompatibilidades

1. **Agent reviewer com Write/Edit/Bash.** Isolamento textual é insuficiente.
2. **Allowlist não validada nesta IDE.** A CLI documenta `tools` e `disallowedTools`; a Fase 0.2 não testou bloqueio efetivo.
3. **`permissionMode: plan`.** Documentado na CLI; não observado nesta IDE.
4. **Colisão de nome** skill/agent `code-reviewer`.
5. **Description inflada** no agent atual.
6. **Review obrigatória em tarefa trivial** (`requesting-code-review`, `clean-code` CRITICAL).
7. **`--fix` automático** em `lint-and-validate` altera código durante “validação”.
8. **Ferramentas assumidas** (Ruff, mypy, ESLint) como se fossem universais.
9. **LLM contradizendo o linter** ou inventando falha sem cenário.
10. **Escopo inchado:** Boy Scout, nits de estilo, refactor fora do diff.
11. **Prompt injection** em texto de PR — a skill v2 trata isso; o agent atual não.
12. **Sobreposição com `bugbot`.** Dois reviewers sem critério geram ruído. O agent próprio só se justifica por portabilidade e pelo contrato P0–P3; isso deve ser reavaliado quando `bugbot` for exercitado.
13. **Fases futuras.** Review não substitui suíte de testes, auditoria de segurança nem perfil de performance.
14. **Scripts** `lint_runner.py`, `type_coverage.py`, `find-polluter.sh` não foram executados.

---

## 9. Componentes recomendados

Nada será copiado nesta fase.

Depois da aprovação:

1. **Skill de revisão** adaptada de `development/code-reviewer`, leitura seletiva de `bug-patterns.md`.
2. **Um agent `code-reviewer`** em `.cursor/agents/`, description curta, corpo alinhado à skill, tools de leitura **após** teste de isolamento.
3. **Skill de debugging** adaptada de `systematic-debugging`, com crédito MIT.
4. **Verificação de conclusão:** skill curta + regra em `AGENTS.md`.
5. **Detecção de ferramentas do projeto:** adaptação mínima de `lint-and-validate`, sem instalar e sem `--fix` na review.

Não recomendar skills separadas para SOLID, DRY, KISS, YAGNI, naming ou logging. Logging e tratamento de erro entram no checklist da review quando o diff os tocar.

`bugbot` nativo permanece disponível; o Cursor Code não deve invocá-lo em paralelo ao agent próprio na mesma tarefa, salvo decisão futura.

---

## 10. Proposta de fluxo de code review

Nada disto será implementado agora.

```
Implementação termina
  verificação determinística do projeto (se houver ferramenta configurada)
  skill verification-before-completion: sem evidência, não declarar pronto

Critério da seção 12 verdadeiro?
  não -> o autor (agente principal) faz autocheck curto; sem subagent
  sim -> delegar code-reviewer

Reviewer
  lê TAREFA_ATUAL.md (plano, aceitação, fora de escopo)
  obtém o diff da tarefa (não HEAD~1 às cegas)
  lê arquivos do diff e callers necessários
  consulta saída de lint/tipos/testes já executados; não reinstala nada
  só reporta achado com file:line, cenário e impacto
  classifica P0–P3; nits à parte, no máximo três
  não edita, não refatora fora do escopo, não “melhora” estilo
  devolve veredito: bloquear / seguir com correções / seguir

Pai
  corrige P0 e P1 antes de pedir aprovação
  P2: corrige ou registra no arquivo da tarefa
  P3: opcional
  nova verificação determinística após correção
  handoff cita o veredito, sem recopiar o relatório inteiro
```

O reviewer considera requisitos e o plano aprovado. Achado que só existe porque o plano mudou volta ao usuário, não vira refactor silencioso.

---

## 11. Classificação de severidade

Usar P0–P3. Mapear o vocabulário da skill (Critical/High/Medium/Low) para esta escala.

| Nível | Nome | Critério objetivo | Efeito |
|---|---|---|---|
| **P0** | crítico | Explorável; perda ou corrupção de dados; quebra de authn/authz; crash no caminho principal; migration destrutiva; segredo exposto | Bloqueia conclusão. Correção obrigatória. |
| **P1** | grave | Comportamento errado em uso normal; caller quebrado fora do diff; contrato público alterado sem atualizar consumidor; regressão reproduzível | Bloqueia conclusão. Correção obrigatória. |
| **P2** | relevante | Falha em borda plausível; erro engolido; recurso não libertado; teste ausente no caminho novo quando o projeto já testa aquele módulo; invariante local violada | Não ignora. Corrige ou registra risco aceito pelo usuário. |
| **P3** | baixo | Robustez menor, mensagem enganosa, duplicação local sem efeito funcional | Opcional. Não bloqueia. |

Regras:

- Sem cenário de falha, não há P0–P2. No máximo P3, ou nada.
- Preferência de estilo, nome ou formatação **não** é severidade, salvo regra explícita do repositório **e** ausência de linter que já a imponha.
- Problema pré-existente que o diff não piora fica de fora, salvo P0 de segurança introduzido ou tornado alcançável pela mudança.
- Contagens do relatório usam só achados reais.

---

## 12. Critérios de acionamento da revisão

A revisão independente **não** é padrão.

### 12.1 Sem subagent

- Typo, comentário, formatação já coberta pelo linter do projeto.
- Mudança local em um arquivo, sem contrato, persistência, authn/authz ou concorrência.
- Documentação que não altera comportamento.

Autocheck: diff + ferramentas do projeto, se existirem.

### 12.2 Com subagent `code-reviewer`

Qualquer um:

- mais de um módulo ou superfície pública;
- lógica de negócio, dinheiro, permissão ou dado pessoal;
- tratamento de erro ou concorrência alterado;
- correção de bug (depois da causa raiz);
- o usuário pede revisão;
- a verificação determinística falhou e a correção não é óbvia;
- há P0/P1 possível em caller fora do diff.

### 12.3 Relação com a revisão arquitetural (0.3.2)

- Arquitetura: desenho, fronteiras, alternativas — **antes** de implementar, quando o critério 0.3.2 disparar.
- Código: diff, regressão, contrato implementado — **depois** de implementar, quando o critério 12.2 disparar.
- Não disparar os dois em typo.
- Não disparar os dois em toda feature média: arquitetura se o desenho for incerto; código se o diff for arriscado.

### 12.4 Aprovação humana

Pedir aprovação se restar P0/P1, se o usuário precisar aceitar um P2, ou se a correção mudar escopo.

---

## 13. Estratégia de integração com ferramentas determinísticas

O framework **não** depende de Ruff, Black, mypy, Pyright, ESLint, Prettier ou tsc.

Ordem:

1. Ler configs do repositório alvo (`pyproject.toml`, `ruff.toml`, `mypy.ini`, `package.json` scripts, `tsconfig`, `eslint`, `Makefile`, CI).
2. Se um comando de qualidade já existir, executá-lo **como está**. Não instalar o que faltar.
3. Guardar a saída como evidência (exit code, erros, arquivos).
4. A review interpreta o diff; não reescreve o diagnóstico da ferramenta.
5. Se a ferramenta e o LLM divergirem, prevalece a ferramenta no que ela mede (sintaxe, tipo, lint). O LLM pode apontar bug que a ferramenta não cobre, com cenário.
6. `--fix` / format só com pedido explícito, nunca como efeito colateral da review.
7. Se não houver ferramenta, declarar “não verificado por análise estática” em vez de inventar um gate.

`lint_runner.py` do catálogo detecta Node/Python de forma limitada e não foi executado. Um script futuro em `scripts/` só entra depois de revisão própria.

Auditoria de dependências (`npm audit`, `pip-audit`) fica para a fase de segurança, salvo CVE óbvio já reportado pelo projeto.

---

## 14. Integração com os componentes selecionados anteriormente

| Peça anterior | Papel na qualidade |
|---|---|
| Skill de planejamento / `TAREFA_ATUAL.md` | Review lê plano e aceitação; não replaneja |
| Skill de requisitos | Aceitação vira oráculo da review |
| Skill `architecture` / agent `architect-reviewer` | Desenho; não substitui review de diff |
| `database-design` / `api-patterns` | Review confere se o diff respeita o contrato combinado |
| Handoff | Cita veredito e P0/P1 restantes |
| `docs/DECISOES.md` | Review não reabre ADR aceito sem fato novo |

`AGENTS.md` (quando existir): evidência antes de “concluído”; review independente só pelos critérios da seção 12; não refatorar fora do escopo.

Rules: no máximo uma rule curta de verificação. Não colocar checklist de review em `alwaysApply`. Rule por glob só se um diretório tiver padrão local objetivo.

Skills sob demanda: review (pelo agent), debugging, verificação. Sem skill por princípio.

---

## 15. Ordem sugerida de implementação

Somente após aprovação. A Fase 0.3.4 não começa agora.

1. Texto curto em `AGENTS.md`: evidência, escopo, quando revisar.
2. Adaptar `verification-before-completion`.
3. Adaptar detecção/execução das ferramentas já configuradas no projeto.
4. Adaptar a skill `code-reviewer` e o template de relatório P0–P3.
5. Criar o agent `code-reviewer` e **testar na IDE** se `tools` / `disallowedTools` realmente impedem escrita e shell.
6. Adaptar `systematic-debugging`.
7. Exercitar o fluxo numa tarefa não trivial; confirmar que tarefa trivial não dispara o agent.
8. Só então avaliar `bugbot` nativo versus agent próprio, e adiar débito técnico, refactor e `receiving-code-review`.

A ordem pressupõe planejamento e arquivo de tarefa da Fase 0.3.1 aprovados.

---

## 16. Limitações da auditoria

1. A CLI `grok` continua ausente. Flags `--tools` / `--disallowed-tools` são de modo headless da CLI.
2. A IDE não foi testada quanto a isolamento de tools em agents customizados.
3. `bugbot` e `security-review` nativos não foram invocados nesta fase.
4. Scripts e linters não foram executados.
5. Busca seletiva; componentes com nomes opacos podem ter ficado de fora.
6. Bytes não são tokens.
7. Context7 descreve principalmente a CLI.
8. Não houve review empírica de um diff real com esses componentes.

---

## Encerramento

A Fase 0.3.3 está concluída no nível de auditoria. Nenhum componente foi instalado. A Fase 0.3.4 não foi iniciada. Aguardo aprovação.
