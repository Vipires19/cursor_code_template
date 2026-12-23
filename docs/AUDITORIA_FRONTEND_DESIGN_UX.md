# Auditoria de componentes de Frontend Design, UX e engenharia frontend

**Fase:** 0.3.6  
**Data:** 22 de dezembro de 2026  
**Repositório principal:** `/home/vipires/projetos/cursor_code`  
**Repositório de referência (somente consulta):** `/home/vipires/projetos/claude-code-templates`  
**Commit analisado:** `51690ba21b6836720b2943f916703c399cfc338e` (`51690ba2`)  
**Assunto do commit:** `release: 1.35.0 with --ade (Rex plugins) (#2255)`  
**Estado do repositório de referência:** `main` alinhado com `origin/main`; árvore limpa após a consulta.

Nenhum componente foi instalado, copiado ou executado. Nenhum script externo, instalador, biblioteca frontend, servidor MCP ou navegador foi usado. O Playwright MCP **não** foi invocado. O repositório externo não foi modificado. A Fase 0.3.7 não foi iniciada.

Antecedentes lidos: `docs/AUDITORIA_GROK_BUILD.md`, `docs/VALIDACAO_GROK_BUILD.md`, `docs/AUDITORIA_CONTEXT_ENGINEERING.md`, `docs/AUDITORIA_PLANEJAMENTO_ARQUITETURA.md`, `docs/AUDITORIA_QUALIDADE_CODIGO.md`, `docs/AUDITORIA_TESTES_AUTOMATIZADOS.md`, `docs/AUDITORIA_SEGURANCA.md`, `CHANGELOG.md`.

---

## 1. Resumo executivo

O catálogo de referência tem dezenas de skills, agents, commands e MCPs com “design”, “UI”, “UX”, “frontend”, “a11y” ou “React” no nome. A maior parte é persona inflada, estética imposta, skill presa a uma stack, command Claude, agent que implementa com `Write`/`Edit`/`Bash`, ou MCP de browser já coberto pelo Playwright configurado nesta IDE.

Os dois componentes pedidos como prioridade **existem** no commit atual:

| Componente | Caminho confirmado | Classe |
|---|---|---|
| Skill `frontend-design` | `cli-tool/components/skills/creative-design/frontend-design/` | ADAPTAR |
| Agent `frontend-developer` | `cli-tool/components/agents/development-team/frontend-developer.md` | DESCARTAR |

`frontend-design` é o melhor texto de direção visual encontrado: pede sujeito, público e trabalho principal; exige plano curto antes do código; lista sinais de interface genérica; pede contenção, foco visível, redução de movimento e crítica própria. Ainda assim, o texto original empurra identidade distinta mesmo quando o produto já tem sistema visual, trata o “hero” como abertura padrão e sugere screenshot como prova informal. Não entra sem reescrita.

`frontend-developer` é um implementador multi-framework com description enorme, protocolo fictício de `context-manager`, stack padrão (React 19, Vue 3.5, Angular 20, Vite, Tailwind v4, pnpm, Biome), meta de cobertura 85% e declaração de conformidade WCAG 2.2. Isso contradiz o framework independente de stack, a evidência de testes da Fase 0.3.4 e a regra de não declarar conformidade sem evidência.

Recomendação central:

1. **Skills sob demanda**, não um agent implementador: direção visual e UX; acessibilidade; estados de interface. Engenharia de stack (React, Next.js, Tailwind, shadcn) fica adiada e só entra se o projeto já usar essa stack.
2. **Modelo B** para qualquer subagent futuro: analisa e revisa; a implementação permanece no agente principal. Um agent que escreve UI duplica o agente principal e mistura autoria com revisão.
3. Um único subagent de revisão de interface **só se justifica** em mudança visual ou de fluxo de alto impacto. Skill carregada sob demanda cobre a maioria das tarefas. Description curta. Somente leitura, depois de validar isolamento na IDE.
4. Playwright MCP já disponível serve para inspeção pontual, viewports, console e fluxos. Screenshot ou clique bem-sucedido **não** prova qualidade. Suíte versionada continua no repositório do projeto, como a Fase 0.3.4 já definiu.
5. Design system completo **não** é padrão. Documento enxuto por projeto, candidato `docs/DESIGN_SYSTEM.md`, só quando houver repetição real de tokens e componentes. O agente lê o sistema existente antes de criar peça nova.
6. WCAG 2.2 é referência técnica. Verificação automatizada, revisão de código e validação manual são camadas distintas. Conformidade integral **não** se declara a partir destas skills.

| Classificação | Papel |
|---|---|
| ADOTAR | 0 |
| ADAPTAR | `frontend-design`; `development/accessibility` (atualizar para WCAG 2.2); `react-ui-patterns` (estados, generalizar além de React); ideias de revisão de `web-design-reviewer` e de `ui-ux-designer` (sem copiar o agent) |
| ADIAR | design systems por stack; React/Next.js; Figma; pesquisa com usuários reais; `mobile-design`; performance web; `web-quality-audit`; `form-cro`; `ux-researcher` |
| DESCARTAR | `frontend-developer` e demais agents implementadores; `premium-web-design`; `ui-ux-pro-max`; `theme-factory`; commands Claude; MCPs extras de browser; pipeline de screenshots; agents VS Code; estética 3D/scroll/portfólio |

Nenhum artefato externo entra sem adaptação. Qualidade visual **não** foi comprovada: esta fase leu textos, não renderizou interfaces.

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

O HEAD é o mesmo das Fases 0.3.1 a 0.3.5. Não houve `git pull`, checkout nem alteração de arquivos no repositório de referência.

Licenças específicas observadas nesta fase:

| Componente | Licença | Atribuição |
|---|---|---|
| Maioria em `cli-tool/components/` | MIT do repositório | Manter aviso MIT se houver cópia substancial |
| `frontend-design` | `license: Complete terms in LICENSE.txt`; texto Apache-2.0; **sem** linha de copyright preenchida no apêndice | Apache-2.0; preservar `LICENSE.txt` se o texto for reutilizado |
| `theme-factory` | Apache-2.0 em `LICENSE.txt` | Apache-2.0; fora do recorte de adoção |
| `development/accessibility`, `web-quality-audit` | `license: MIT`; `metadata.author: web-quality-skills` | MIT |
| `react-best-practices` (web-development) | `license: MIT`; `author: Vercel Engineering` | MIT |
| `ui-ux-designer` | comentário CC BY 4.0; autora Madina Gbotoe | CC-BY-4.0; atribuição obrigatória se o texto for reutilizado |
| `scroll-experience`, `3d-web-experience`, `interactive-portfolio` | metadata `vibeship-spawner-skills (Apache 2.0)` | Apache-2.0; fora do recorte |
| `illos-library` | só `source.json`; MIT; `navedux/illos-skills` @ `699eaa363af6828036a5248793dc0f1dd4cff264` | `SKILL.md` ausente em `cli-tool/` |
| `design-to-code` | `LICENSE.txt` na pasta | Fora do recorte; pede token Figma |
| `shadcn` | `source: https://github.com/shadcn-ui/ui/tree/main/skills/shadcn` | Confirmar licença do upstream antes de qualquer reutilização |

Há uma cópia adicional de `frontend-developer` em `.claude/agents/frontend-developer.md` (1 318 bytes), mais curta e focada em React. A fonte da análise prioritária é `cli-tool/components/agents/development-team/frontend-developer.md`.

---

## 3. Metodologia

1. Leitura dos relatórios das fases 0.1, 0.2, 0.3.1, 0.3.2, 0.3.3, 0.3.4 e 0.3.5 e do `CHANGELOG.md`.
2. Confirmação do HEAD do repositório de referência.
3. Consulta ao Context7, biblioteca `/xai-org/grok-build`, sobre `SKILL.md` e frontmatter (`name`, `description`, `when-to-use`, `allowed-tools`, `disable-model-invocation`, `license`), frontmatter de agents (`tools`, `disallowedTools`, `permissionMode`, `skills`, `mcpInheritance`) e descoberta de rules / `AGENTS.md`.
4. Confirmação da existência e leitura integral de `creative-design/frontend-design/SKILL.md` e `development-team/frontend-developer.md`.
5. Busca seletiva em `cli-tool/components/` por `skills/creative-design/`, `skills/web-development/`, `skills/development/accessibility`, `skills/design-to-code/`, agents de frontend/UI/UX/acessibilidade/screenshot, `commands/design/`, `commands/svelte/svelte-a11y.md` e `mcps/browser_automation/`. Termos de busca: UI, UX, design system, tokens, accessibility, WCAG, React, Next.js, Tailwind, visual review, Playwright.
6. Leitura direcionada dos candidatos. Scripts, CSVs e playbooks foram lidos só o bastante para classificar dependência e risco. Nenhum script foi executado. O dashboard foi usado só para confirmar a réplica de `frontend-design`.
7. Classificação contra o layout aprovado, a validação empírica da IDE e as auditorias anteriores, sem duplicar planejamento, arquitetura, revisão de código, testes ou segurança.

Classificações: **ADOTAR**, **ADAPTAR**, **ADIAR**, **DESCARTAR**. Impacto de contexto é qualitativo (tamanho em disco, gatilho, sobreposição). Não é medição de tokens.

Compatibilidade com a IDE (Fase 0.2):

- Skills em `.agents/skills/`; corpo lido quando a skill se aplica.
- Agents em `.cursor/agents/`; delegação observada.
- Rules em `.cursor/rules/*.mdc` com `alwaysApply` e `globs`.
- `AGENTS.md` da raiz carregado; aninhado não carregou.
- Subagents nativos observados: `generalPurpose`, `explore`, `cursor-guide`, `ci-investigator`, `bugbot`, `security-review`, `best-of-n-runner`.
- A CLI documenta `tools`, `disallowedTools`, `permissionMode` e `mcpInheritance`. A Fase 0.2 **não** comprovou que esta IDE aplica allowlist de tools nem herança seletiva de MCP.

A documentação Context7 descreve sobretudo a CLI. Rules `.mdc` e o layout da IDE vêm da Fase 0.2. Onde CLI e IDE divergem, prevalece a Fase 0.2.

O Playwright MCP já está disponível neste ambiente (`user-Playwright`). Esta fase **não** abriu o navegador e **não** invocou essas tools. A presença do namespace comprova disponibilidade da lista de tools; não comprova adequação como suíte versionada nem política de sessão autenticada.

Leitura de skill **não** comprova qualidade visual do resultado em uso real.

---

## 4. Inventário dos componentes

Caminhos relativos a `cli-tool/components/`, salvo indicação. Tamanhos em bytes.

### 4.1 Prioridade

| Nome | Caminho | Tipo | Tamanho | Classe |
|---|---|---|---|---|
| frontend-design | `skills/creative-design/frontend-design/` | skill + LICENSE.txt | SKILL.md 9 390; árvore 19 564 | ADAPTAR |
| frontend-developer | `agents/development-team/frontend-developer.md` | agent | 13 987 | DESCARTAR |
| frontend-developer (cópia) | `.claude/agents/frontend-developer.md` | agent | 1 318 | DESCARTAR (duplicata mais curta, ainda implementadora) |

Confirmados no commit `51690ba2`. A skill tem só `SKILL.md` e `LICENSE.txt`. O agent prioritário não tem arquivos auxiliares.

### 4.2 Skills de design, UX e acessibilidade

| Nome | Caminho | SKILL.md / árvore | Classe |
|---|---|---|---|
| accessibility | `skills/development/accessibility/` | 12 388; refs WCAG 7 324 | ADAPTAR |
| accessibility-auditor | `skills/creative-design/accessibility-auditor/SKILL.md` | 12 120 | DESCARTAR (duplicata WCAG 2.1) |
| web-design-guidelines | `skills/creative-design/web-design-guidelines/SKILL.md` | 1 183 | DESCARTAR |
| ui-design-system | `skills/creative-design/ui-design-system/` | SKILL.md 1 060; script  gerador | ADIAR |
| ui-ux-pro-max | `skills/creative-design/ui-ux-pro-max/` | SKILL.md 13 493; árvore 425 558 | DESCARTAR |
| ux-researcher-designer | `skills/creative-design/ux-researcher-designer/` | SKILL.md 950; script de personas | ADIAR |
| premium-web-design | `skills/creative-design/premium-web-design/SKILL.md` | 60 827 | DESCARTAR |
| theme-factory | `skills/creative-design/theme-factory/` | SKILL.md 3 124; árvore 144 094 | DESCARTAR |
| tailwind-patterns | `skills/creative-design/tailwind-patterns/SKILL.md` | 6 757 | ADIAR |
| mobile-design | `skills/creative-design/mobile-design/` | SKILL.md 15 455; árvore 220 545 | ADIAR |
| figma-implement-design | `skills/creative-design/figma-implement-design/SKILL.md` | 11 540 | ADIAR |
| figma | `skills/creative-design/figma/SKILL.md` | 3 197 | ADIAR |
| figmamcp | `skills/creative-design/figmamcp/` | SKILL.md 2 022; árvore 95 697 | DESCARTAR |
| design-to-code | `skills/design-to-code/` | SKILL.md 4 976; pede token Figma | DESCARTAR |
| web-quality-audit | `skills/development/web-quality-audit/` | SKILL.md 6 628; script `analyze.sh` | ADIAR |
| form-cro | `skills/business-marketing/form-cro/SKILL.md` | 10 481 | ADIAR |
| scroll-experience | `skills/creative-design/scroll-experience/SKILL.md` | 6 063 | DESCARTAR |
| 3d-web-experience | `skills/creative-design/3d-web-experience/SKILL.md` | 5 457 | DESCARTAR |
| interactive-portfolio | `skills/creative-design/interactive-portfolio/SKILL.md` | 5 475 | DESCARTAR |
| illos-library | `skills/creative-design/illos-library/source.json` | stub | DESCARTAR |

### 4.3 Skills de engenharia frontend e stack

| Nome | Caminho | SKILL.md / árvore | Classe |
|---|---|---|---|
| react-ui-patterns | `skills/development/react-ui-patterns/SKILL.md` | 6 488 | ADAPTAR |
| react-patterns | `skills/development/react-patterns/SKILL.md` | 3 796 | ADIAR |
| react-dev | `skills/development/react-dev/` | SKILL.md 10 288; árvore 121 374 | ADIAR |
| react-best-practices (web-development) | `skills/web-development/react-best-practices/` | SKILL.md 7 375; árvore 111 227 | ADIAR |
| react-best-practices (development) | `skills/development/react-best-practices/` | SKILL.md 5 250; árvore 131 103 | DESCARTAR (duplicata de nome) |
| react-component-performance | `skills/web-development/react-component-performance/` | SKILL.md 4 779 | ADIAR |
| react-state-management | `skills/web-development/react-state-management/SKILL.md` | 11 929 | ADIAR |
| nextjs-app-router-patterns | `skills/web-development/nextjs-app-router-patterns/` | SKILL.md 1 197; playbook | ADIAR |
| shadcn | `skills/web-development/shadcn/` | SKILL.md 16 269; árvore 69 686 | ADIAR |
| tailwind-design-system | `skills/web-development/tailwind-design-system/` | SKILL.md 1 202; playbook  | ADIAR |
| web-performance-optimization | `skills/web-development/web-performance-optimization/SKILL.md` | 16 073 | ADIAR |
| progressive-web-app | `skills/web-development/progressive-web-app/SKILL.md` | 12 638 | ADIAR |
| zustand-store-ts | `skills/web-development/zustand-store-ts/SKILL.md` | 1 724 | ADIAR |
| tanstack-query-expert | `skills/web-development/tanstack-query-expert/SKILL.md` | 9 070 | ADIAR |
| zod-validation-expert | `skills/web-development/zod-validation-expert/SKILL.md` | 9 624 | ADIAR |

`web-performance-optimization` ainda cita FID; INP substituiu FID. Performance fica para auditoria futura, como as fases 0.3.3 e 0.3.4 já reservaram.

### 4.4 Agents

| Nome | Caminho | Bytes | Classe |
|---|---|---|---|
| ui-ux-designer | `agents/development-team/ui-ux-designer.md` | 19 832 | ADAPTAR (ideias de revisão; não copiar o agent) |
| ui-designer | `agents/development-team/ui-designer.md` | 8 161 | DESCARTAR |
| accessibility-tester | `agents/accessibility/accessibility-tester.md` | 16 750 | ADIAR (procedimento; o agent atual não entra) |
| accessibility-tester | `agents/development-tools/accessibility-tester.md` | 9 953 | DESCARTAR (mesmo `name`; WCAG 2.1/3.0) |
| web-accessibility-checker | `agents/web-tools/web-accessibility-checker.md` | 1 408 | DESCARTAR |
| accessibility | `agents/web-tools/accessibility.md` | 12 617 | DESCARTAR |
| expert-react-frontend-engineer | `agents/web-tools/expert-react-frontend-engineer.md` | 24 922 | DESCARTAR |
| aem-frontend-specialist | `agents/web-tools/aem-frontend-specialist.md` | 20 047 | DESCARTAR |
| nextjs-architecture-expert | `agents/web-tools/nextjs-architecture-expert.md` | 6 097 | DESCARTAR (já na 0.3.2) |
| screenshot-ui-analyzer | `agents/ui-analysis/screenshot-ui-analyzer.md` | 1 808 | DESCARTAR |
| screenshot-reviewer | `agents/ui-analysis/screenshot-reviewer.md` | 2 285 | DESCARTAR |
| screenshot-interaction-analyzer | `agents/ui-analysis/screenshot-interaction-analyzer.md` | 2 117 | DESCARTAR |
| screenshot-synthesizer | `agents/ui-analysis/screenshot-synthesizer.md` | 2 241 | DESCARTAR |
| screenshot-business-analyzer | `agents/ui-analysis/screenshot-business-analyzer.md` | 2 107 | DESCARTAR |
| se-ux-ui-designer | `agents/expert-advisors/se-ux-ui-designer.md` | 10 447 | DESCARTAR |
| ux-researcher | `agents/business-marketing/ux-researcher.md` | 13 870 | ADIAR |
| cli-ui-designer | `agents/development-team/cli-ui-designer.md` | 10 664 | DESCARTAR |
| ascii-ui-mockup-generator | `agents/development-tools/ascii-ui-mockup-generator.md` | 2 362 | DESCARTAR |

### 4.5 Commands, MCPs e outros

| Nome | Caminho | Tipo | Classe |
|---|---|---|---|
| web-design-reviewer | `commands/design/web-design-reviewer.md` | command, 10 518 | DESCARTAR (veículo); ideias ADAPTAR |
| svelte-a11y | `commands/svelte/svelte-a11y.md` | command, 2 699 | DESCARTAR |
| nextjs-component-generator e demais `commands/nextjs-vercel/` | commands | DESCARTAR |
| playwright-mcp.json e demais `mcps/browser_automation/` | MCP `npx` | DESCARTAR |
| canvas-design, algorithmic-art, imagegen, remotion, slack-gif, meme-factory, diagramas | skills de mídia | DESCARTAR neste recorte |

Não foram encontrados componentes com os nomes literais `design-tokens`, `visual-hierarchy`, `form-design` ou `dashboard-design`. Esses temas aparecem diluídos nas skills acima. `form-cro` é o único artefato dedicado a formulários, e o objetivo declarado é conversão.

---

## 5. Análise individual

Tamanhos em bytes. Impacto de contexto é estimativa qualitativa.

### 5.1 frontend-design — ADAPTAR

Ver seção 6.

### 5.2 frontend-developer — DESCARTAR

Ver seção 7.

### 5.3 development/accessibility — ADAPTAR

- **Tipo:** skill + `references/WCAG.md`.
- **Finalidade:** orientar HTML semântico, contraste, teclado, formulários, ARIA, movimento e checklist de teste.
- **Frontmatter:** `name`, `description` com gatilhos, `license: MIT`, `metadata.author: web-quality-skills`.
- **Dependências:** nenhuma para o texto. O checklist sugere `npx lighthouse` e `npm install @axe-core/cli -g`.
- **Scripts:** nenhum na pasta da skill.
- **Compatibilidade:** Markdown portátil. Instalação global e WCAG 2.1 como teto impedem cópia.
- **Licença:** MIT.
- **Impacto:** médio se lida em toda tarefa de UI; baixo se só em mudança de interface.
- **Qualidade:** a melhor base de acessibilidade do catálogo. Exemplos de label, `aria-invalid`, foco, skip link e `prefers-reduced-motion` são concretos. Distingue ferramenta automática de teste manual.
- **Problemas:** referência WCAG 2.1; `WCAG.md` intitula-se “WCAG 2.1 Quick Reference” e omite 2.4.11, 2.5.7, 2.5.8 e 3.3.8; o critério 4.1.1 Parsing foi removido na 2.2 e ainda aparece; o texto diz que AA é “legal requirement in many jurisdictions”, o que esta auditoria não valida; o exemplo de `:focus { outline: none; }` seguido de `:focus-visible` é aceitável só se o fallback de foco permanecer visível.
- **Sobreposição:** `accessibility-auditor`, agents `accessibility-tester`, `web-quality-audit`.
- **Adaptação:** WCAG 2.2 como referência; separar recomendação, checagem automática e validação manual; proibir declarar conformidade integral; não instalar axe/Lighthouse; usar só ferramenta já presente no projeto; incluir 2.5.8 (alvo mínimo 24×24 CSS px, com exceções) sem apagar a prática de 44×44 em toque quando o produto for mobile.
- **Justificativa:** cobre o recorte de acessibilidade pedido; precisa atualização normativa e recusa de instalação.

### 5.4 accessibility-auditor — DESCARTAR

- **Tipo:** skill, 12 120 bytes. Sem `license` no frontmatter.
- **Finalidade:** o mesmo recorte de a11y, em WCAG 2.1, com declaração de acessibilidade de exemplo e menção a ADA/Section 508.
- **Problemas:** duplicata mais rasa; landmarks com `role` redundante em `<header>`/`<main>`; “div acessível” com `role="button"` como solução paralela ao `<button>` nativo; conformidade legal sem evidência.
- **Justificativa:** `development/accessibility` cobre o mesmo terreno com melhor estrutura e licença explícita. Manter as duas colide em propósito e infla o catálogo.

### 5.5 react-ui-patterns — ADAPTAR

- **Tipo:** skill, 6 488 bytes. Frontmatter: `name`, `description`. Sem licença própria além do MIT do repositório.
- **Finalidade:** estados de carregamento, erro, vazio; não piscar spinner quando já há dado; retry; divulgação progressiva.
- **Qualidade:** a regra “só mostre loading quando não há dado” e a árvore erro → loading → vazio → conteúdo são o melhor texto de estados de UI encontrado. Exemplos em React/TypeScript.
- **Limite:** presa a hooks e JSX. Não cobre confirmação destrutiva, busca/filtro/paginação nem formulário em profundidade.
- **Adaptação:** extrair o contrato de estados para uma skill de UX independente de stack; o agente principal aplica no framework do projeto.
- **Justificativa:** estados de carregamento, vazio e erro são qualidade de experiência, não detalhe de React.

### 5.6 ui-ux-designer — ADAPTAR (ideias; não o agent)

- **Tipo:** agent, 19 832 bytes. `tools: Read, Grep, Glob, WebFetch`. Licença CC BY 4.0 no comentário.
- **Finalidade:** crítica de UI/UX com heurísticas, acessibilidade e combate a estética genérica.
- **Pontos úteis:** pede evidência; distingue crítica vaga de crítica específica; lista anti-padrões de usabilidade (alvo pequeno, navegação escondida no desktop, glassmorphism ilegível); tools de leitura combinam com o modelo B.
- **Problemas:** 19 KB; estatísticas de eye-tracking e “aumento de 20–40%” apresentadas como fato operacional; dogma de navegação à esquerda e recusa de fontes de sistema; “Always provide code” mistura revisão com implementação; “Always cite sources” infla a resposta; `WebFetch` desnecessário para revisão local; description longa.
- **Adaptação:** se houver subagent de revisão, reescrever curto, somente leitura, sem métricas inventadas, sem impor paleta, sem implementar. As ideias entram na skill de revisão, não este arquivo.
- **Justificativa:** o papel de crítico é o modelo certo; o texto atual é grande, prescritivo e juridicamente CC-BY.

### 5.7 web-design-reviewer (command) — DESCARTAR o veículo; ideias ADAPTAR

- **Tipo:** command Claude, 10 518 bytes. Frontmatter `allowed-tools: Bash, Read`. Sem `name` de skill.
- **Finalidade:** inspecionar site em execução, capturar tela, achar overflow/overlap/contraste, corrigir código, reverificar.
- **Pontos úteis:** viewports 375 / 768 / 1280 / 1920; lista de problemas de layout; Playwright MCP como implementação de referência (`browser_navigate`, `browser_snapshot`, `browser_take_screenshot`, `browser_click`, `browser_resize`, `browser_console_messages`); correção mínima; não ignorar design system existente; limite de três tentativas.
- **Problemas:** command com sintaxe Claude; mistura revisão e correção; sugere produção para review somente leitura; pede instalar `@playwright/mcp@latest`; trata screenshot como etapa de conclusão.
- **Compatibilidade:** a Fase 0.2 não adotou commands planos como estrutura definitiva.
- **Justificativa:** o fluxo de inspeção informa a proposta Playwright desta fase. O command não entra. Correção fica no agente principal, depois da revisão.

### 5.8 ui-design-system — ADIAR

- **Tipo:** skill stub (1 060 bytes) + `scripts/design_token_generator.py`.
- **Finalidade:** gerar paleta, escala tipográfica, grade de 8 pt, sombras e breakpoints a partir de uma cor de marca.
- **Risco:** cria sistema completo mesmo quando o projeto ainda não justifica; estilos `modern` / `classic` / `playful` são estética pronta; o script não foi executado.
- **Justificativa:** tokens gerados sem ler o produto existente contradizem “respeitar o sistema visual já estabelecido”. Reavaliar só se um projeto pedir geração de tokens e já tiver marca definida.

### 5.9 ui-ux-pro-max — DESCARTAR

- **Tipo:** skill + scripts Python + CSVs. Árvore 425 558 bytes. Description enorme, com estilos, stacks e ações genéricas (`plan`, `build`, `fix`, `refactor`).
- **Finalidade:** buscar paletas, fontes, estilos e guidelines; gerar “design system” por script.
- **Dependências:** Python; caminho `.claude/skills/ui-ux-pro-max/`; default `html-tailwind`; menção a MCP shadcn.
- **Problemas:** description dispara em quase qualquer tarefa de UI; `--design-system` é obrigatório no fluxo; catálogo de glassmorphism/claymorphism; instalação de Python; árvore grande; números de paletas/fontes divergem entre description e corpo.
- **Justificativa:** incompatível com carga sob demanda, independência de stack e recusa de estética universal. As regras curtas de contraste, foco e alvo de toque já existem em skills menores.

### 5.10 premium-web-design — DESCARTAR

- **Tipo:** skill, 60 827 bytes. Sem `license` no frontmatter.
- **Finalidade:** sites “Awwwards” em React `.jsx`, com motion coreografado, 3D Spline e estrutura única por sessão.
- **Gatilho perigoso:** dispara em “make it look professional”, “not generic” ou insatisfação com estética de IA.
- **Problemas:** impõe luxo e novidade; lista negra de fontes comuns, inclusive as que um produto já usa; pede desktop-first; exige motion e pesquisa de cinco sites; sugere logos e nomes fictícios; 60 KB; compete com `frontend-design` e declara que dashboards ficam com essa outra skill, mas o gatilho “profissional” captura produto interno.
- **Justificativa:** criatividade visual acima de usabilidade, identidade existente e adequação ao público. Fora do framework.

### 5.11 theme-factory — DESCARTAR

- **Tipo:** skill + 10 temas + PDF. Apache-2.0.
- **Finalidade:** aplicar paleta e fontes prontas a slides, docs e landing pages.
- **Justificativa:** temas universais substituem a identidade do produto. Útil para artefato pontual de apresentação, não para o núcleo de engenharia de software.

### 5.12 web-design-guidelines — DESCARTAR

- **Tipo:** skill, 1 183 bytes.
- **Finalidade:** baixar regras de `https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md` a cada revisão.
- **Problemas:** depende de rede e de conteúdo mutável fora do repositório; `argument-hint` é útil, o restante é stub.
- **Justificativa:** o Cursor Code versiona o próprio critério. Busca remota a cada review impede auditoria reproduzível.

### 5.13 ux-researcher-designer — ADIAR

- **Tipo:** skill stub + `persona_generator.py`.
- **Finalidade:** personas, jornada, teste de usabilidade.
- **Risco:** o script contém arquétipos e citações pré-fabricadas (`power_user`, `casual_user`). Persona sem dado real é ficção.
- **Justificativa:** pesquisa com usuários só faz sentido com dado fornecido. O agent `ux-researcher` já pede pausa humana e recusa inventar segmento. Adiar até haver projeto com pesquisa real.

### 5.14 Agents de acessibilidade — DESCARTAR os atuais; procedimento ADIAR

- `agents/accessibility/accessibility-tester.md` (16 750): o melhor procedimento (WCAG 2.2, axe ≥ 4.5, distinção automático/manual, somente leitura declarada). Ainda pede `npx`, tem description enorme, `WebFetch`/`WebSearch` e `model: sonnet`. Não entra agora. A skill adaptada de a11y cobre o núcleo. Reavaliar agent dedicado só se a revisão de UI não bastar.
- `agents/development-tools/accessibility-tester.md`: mesmo `name`; WCAG 2.1/3.0; `Bash`; pede `context-manager`; “Implement solutions”. DESCARTAR.
- `web-accessibility-checker`: persona curta com `Write`. DESCARTAR.
- `agents/web-tools/accessibility.md`: tools de VS Code (`edit/editFiles`, `runCommands`). DESCARTAR.

Colisão de `name: accessibility-tester` em duas pastas. A Fase 0.2 mostrou deduplicação por nome.

### 5.15 ui-designer, frontend implementadores e agents VS Code — DESCARTAR

- `ui-designer`: description com três `<example>`; `Write`/`Edit`/`Bash`; `context-manager`; entrega “47 components” e Figma. Implementa design, não revisa.
- `expert-react-frontend-engineer` (24 922) e `aem-frontend-specialist`: tools VS Code; stack ou CMS específicos.
- `se-ux-ui-designer`: JTBD/Figma com tools VS Code.
- `cli-ui-designer`: estética terminal como padrão visual.
- `ascii-ui-mockup-generator`: ASCII pode ajudar ideação; um agent permanente para isso não se justifica. ASCII no plano da skill `frontend-design` basta.

### 5.16 Pipeline `ui-analysis` — DESCARTAR

Cinco agents pequenos que extraem JSON de screenshot, sintetizam tarefas e revisam a lista. `screenshot-reviewer` escreve. O fluxo pressupõe vários subagents por imagem, `TodoWrite` e `Write`. A IDE já lê imagem quando o usuário anexa. Um pipeline permanente gasta description e fragmenta a revisão.

### 5.17 Skills de stack — ADIAR

`react-patterns`, `react-dev`, `react-best-practices` (web-development), `react-state-management`, `react-component-performance`, `nextjs-app-router-patterns`, `shadcn`, `tailwind-patterns`, `tailwind-design-system`, `zustand-store-ts`, `tanstack-query-expert`, `zod-validation-expert`, `progressive-web-app`.

Motivo comum: o framework permanece independente de stack. Essas skills só fazem sentido quando o repositório alvo já usa a tecnologia. `shadcn` ainda injeta `` !`npx shadcn@latest info --json` `` no corpo, sintaxe de command Claude, e manda preferir registry a componente próprio. `react-best-practices` existe duas vezes com o mesmo `name`; a cópia em `development/` é DESCARTAR por colisão.

Performance React/web (`react-best-practices`, `react-component-performance`, `web-performance-optimization`) fica para a auditoria futura de performance, sem duplicar agora.

### 5.18 Figma e design-to-code — ADIAR ou DESCARTAR

- `figma` e `figma-implement-design`: exigem MCP Figma, OAuth e, no segundo, setup Codex. Esta fase não instala MCP. ADIAR até um projeto trabalhar a partir de arquivo Figma autorizado.
- `figmamcp` e `design-to-code`: setup de MCP ou token pessoal Figma, `coderio`, stack React/Vite/Tailwind. DESCARTAR.

### 5.19 Demais — DESCARTAR ou ADIAR

| Componente | Classe | Motivo |
|---|---|---|
| `mobile-design` | ADIAR | 220 KB de referências nativas; scripts obrigatórios; web responsivo não é app iOS/Android |
| `web-quality-audit` | ADIAR | mistura performance, SEO e a11y; script HTML local; fase de performance ainda não aberta |
| `form-cro` | ADIAR | formulário pelo prisma de conversão; útil depois, com regra de não remover campo exigido pelo negócio |
| `ux-researcher` | ADIAR | pesquisa com dado do usuário; description enorme; `WebSearch` |
| `scroll-experience`, `3d-web-experience`, `interactive-portfolio` | DESCARTAR | efeito e nicho; risco de motion e 3D sem necessidade |
| commands `nextjs-vercel/*`, `svelte-a11y` | DESCARTAR | commands Claude; stack |
| MCPs `browser_automation/*` | DESCARTAR | Playwright já configurado; `npx` de pacote; a fase proíbe MCP novo |
| `illos-library` | DESCARTAR | só `source.json` |
| mídia (`canvas-design`, `imagegen`, `remotion`, GIF, meme, diagramas) | DESCARTAR neste recorte | fora de produto digital de engenharia; C4/mermaid já adiados na 0.3.2 |

---

## 6. Análise aprofundada de frontend-design

### 6.1 Existência e estrutura

Confirmado em `cli-tool/components/skills/creative-design/frontend-design/SKILL.md` (9 390 bytes) e `LICENSE.txt` (Apache-2.0). Frontmatter: `name: frontend-design`; `description` curta e específica; `license: Complete terms in LICENSE.txt`. Sem `allowed-tools`, scripts, hooks ou comandos. Sem dependência de runtime.

A description diz: orientação para design visual distinto e intencional ao criar UI nova ou remodelar existente; direção estética, tipografia e escolhas que não pareçam padrão de template.

### 6.2 O que o texto faz bem

1. **Sujeito antes do estilo.** Se o brief não diz o produto, o público e o trabalho principal, a skill pede isso antes de desenhar. Isso atende identidade, propósito e público-alvo.
2. **Plano curto antes do código.** Tokens de cor (4–6 hex nomeados), papéis tipográficos, conceito de layout com prosa e ASCII, princípios do que torna a peça específica. Depois, revisão do plano contra o brief.
3. **Anti-genérico observável.** Lista sinais atuais de página gerada: creme + serif + terracota; fundo quase preto com acento ácido; layout broadsheet; kit de cards SaaS; eyebrows em caixa alta; metadados com ponto médio. Trata esses traços como defaults, não como proibições absolutas: se o brief pedir um deles, o brief vence.
4. **Tipografia com função.** Uma ou duas famílias; escala clara; linha abaixo de 80 caracteres; evitar acento em uma só palavra, caixa alta ornamental e labels inúteis.
5. **Estrutura como informação.** Numeração 01/02/03 só quando o conteúdo é sequência.
6. **Movimento com parcimônia.** Motion não disparado pelo usuário só para um momento; motion que responde à ação é bem-vindo. Fade-and-slide em toda seção é tratado como default genérico.
7. **Copy como interface.** Nomear pelo que a pessoa faz; CTA com o verbo da ação; mesmo nome no botão e no retorno; erro e vazio como orientação.
8. **Piso de qualidade.** Responsivo até mobile, foco visível, redução de movimento, contraste, paleta harmônica.
9. **Autocrítica.** “Gastar ousadia em um lugar”; remover um acessório; screenshot só “if your environment supports it”.

### 6.3 O que impede adoção literal

1. **Persona de estúdio.** “Design lead” pago para ponto de vista distinto e risco estético. Em produto existente, o trabalho principal é continuidade, não estreia de identidade.
2. **Hero como abertura padrão.** “The hero is the first thing viewers will see” serve a landing page. Dashboard, formulário e ferramenta interna começam pela tarefa.
3. **Sistema existente pouco operacionalizado.** O texto diz que o brief vence e que há equilíbrio com o que o designer já faz. Não manda ler tokens, componentes, CSS ou `docs/` do projeto antes de inventar paleta.
4. **Fontes externas implícitas.** Pede famílias deliberadas, “not the default families”. Não exige Google Fonts, mas também não manda preferir a tipografia já carregada.
5. **Memória entre sessões.** “If you have a space to quickly jot down notes” não aponta arquivo. No Cursor Code, isso seria `docs/` ou o arquivo da tarefa, não memória implícita.
6. **Screenshot como crítica.** Útil como inspeção. Insuficiente como prova de usabilidade, acessibilidade ou regressão.
7. **Acessibilidade só no piso.** Há foco, contraste e reduced motion. Não há teclado, label, erro acessível, alvo de toque nem WCAG 2.2.
8. **UX de fluxo pouco coberta.** Copy de erro e vazio aparece. Arquitetura da informação, confirmação destrutiva, busca, filtro e paginação ficam de fora.
9. **Licença Apache-2.0 sem copyright preenchido.** Reutilização exige preservar o `LICENSE.txt` e registrar a origem.

### 6.4 Qualidade visual

A skill descreve um processo capaz de reduzir defaults genéricos. Isso **não** comprova que uma sessão futura produzirá interface adequada. A validação empírica fica para depois da adaptação, com produto real, identidade existente e viewports.

### 6.5 Adaptação proposta (não implementada)

Reescrever como skill sob demanda, description curta, sem persona de estúdio:

- Ler identidade, tokens, componentes e telas existentes **antes** de propor direção.
- Se o sistema visual já existe, estender; criar paleta nova só quando o produto ainda não tiver sistema ou o usuário pedir redesenho.
- Plano curto no arquivo da tarefa: propósito, público, hierarquia, tipo, cor, espaçamento, o que reutilizar, o que não fazer.
- Distinguir landing, ferramenta interna, formulário e dashboard. Sem hero obrigatório.
- Recusar estética universal, fonte externa, animação, gradiente ou biblioteca sem necessidade.
- Usabilidade e regra de negócio vencem novidade visual.
- Melhoria visual não altera contrato, regra ou dado sem aprovação.
- Acessibilidade mínima no mesmo fluxo; revisão WCAG profunda na skill de a11y.
- Playwright só quando a mudança afetar a interface renderizada e o ambiente for local ou de teste autorizado.
- Apache-2.0 e origem registradas.

**Classe:** ADAPTAR. É o candidato certo para direção visual. O texto atual ainda privilegia distinção sobre continuidade.

---

## 7. Análise aprofundada de frontend-developer

### 7.1 Existência e estrutura

Confirmado em `cli-tool/components/agents/development-team/frontend-developer.md` (13 987 bytes). Frontmatter: `name: frontend-developer`; `description` com três blocos `<example>` longos; `tools: Read, Write, Edit, Bash, Glob, Grep`. Sem `disallowedTools`, `permissionMode` ou `mcpInheritance`.

Há cópia em `.claude/agents/frontend-developer.md` (1 318 bytes), description curta, `model: sonnet`, `tools: Read, Write, Edit, Bash`, foco em React. Também implementa.

### 7.2 Finalidade declarada

Construir aplicações frontend completas em React, Vue e Angular, com integração full-stack, design system multi-framework, testes e deploy. Os exemplos prometem WCAG 2.2, cobertura 85–90%, TanStack Query, Zustand, Tailwind v4 e consulta obrigatória a `context-manager`.

### 7.3 Problemas que impedem adoção e adaptação rasa

1. **Modelo A (implementa).** `Write`, `Edit` e `Bash` fazem do subagent um segundo autor. As fases 0.3.2, 0.3.3 e 0.3.5 concentraram autoria no agente principal e revisão em subagent somente leitura. Isolamento por frontmatter **não** foi validado nesta IDE.
2. **Description enorme.** Os três exemplos entram na lista de delegação e gastam contexto em toda sessão que liste agents.
3. **`context-manager` inexistente.** O passo inicial é obrigatório e aponta para um agent descartado na Fase 0.3.1. O protocolo JSON não tem destinatário neste framework.
4. **Stack obrigatória de fato.** Defaults: React 19+, Vue 3.5+, Angular 20+, Next.js 15, Vite 6, Biome ou ESLint 9, pnpm, Tailwind v4, Vitest, Testing Library, Playwright, Storybook. Projeto Vue 2, CSS Modules, npm ou Jest seria empurrado a upgrade.
5. **Independência de stack violada.** O Cursor Code pode atender React, Next.js, TypeScript, Vite e Tailwind quando o projeto já os usa. Não pode torná-los requisito.
6. **Cobertura 85% e CI gate.** A Fase 0.3.4 recusou pirâmide percentual e gate inventado.
7. **Conformidade WCAG 2.2 declarada no entregável.** “Includes … WCAG 2.2 compliance” no modelo de conclusão, sem evidência.
8. **Seletores `data-testid` preferidos a papéis ARIA.** A Fase 0.3.4 e a prática de acessibilidade preferem papel e nome acessível quando existirem.
9. **Performance misturada.** Core Web Vitals, RSC, Compiler. A auditoria de performance ainda não começou; a de arquitetura já trata fronteira.
10. **Rede de agents fictícia.** `ui-designer`, `backend-developer`, `qa-expert`, `performance-engineer`, `websocket-engineer`, `deployment-engineer`, `security-auditor`, `database-optimizer`. Nenhum desses contratos existe no Cursor Code.
11. **Afirmações técnicas a verificar na implementação, não a copiar.** “React Compiler — do NOT recommend manual useMemo” depende da versão real do projeto. Context7 não foi usado para revalidar APIs React nesta fase porque o agent será descartado, não portado.
12. **Handoff em JSON e changelog de toolchain.** Duplica planejamento e documentação já previstos.

### 7.4 O que o texto tem de aproveitável, fora do agent

Poucos lembretes cabem em skill de engenharia futura, sempre condicionados ao projeto: separar estado de servidor e estado de UI; estados de erro de API; TypeScript estrito se o projeto já for TypeScript; não adicionar dependência sem necessidade; componente grande demais. Isso **não** justifica manter o agent.

### 7.5 Modelo A versus modelo B

| Critério | A. Agent que implementa | B. Agent que revisa |
|---|---|---|
| Autoria | Segundo implementador; conflito com o principal | Principal implementa; revisor aponta |
| Contexto | Precisa do código, do plano e das tools de escrita | Lê diff, tela e critérios; devolve achados |
| Sobreposição | Duplica skills e o agente principal | Complementa `code-reviewer` no recorte visual/UX |
| Risco | Muda regra de negócio ao “melhorar” UI | Menor, se somente leitura for real |
| Quando vale | Quase nunca, neste framework | Mudança visual ou de fluxo de alto impacto |
| Skill sob demanda | Ainda seria necessária para o principal | Continua necessária; o agent não substitui a skill |

**Decisão recomendada:** modelo B, e mesmo assim **não** criar o agent na primeira implementação. A skill adaptada de design/UX, lida pelo agente principal, cobre a maior parte. O subagent de revisão entra só pelos critérios da seção 16. `frontend-developer` não é a base desse revisor: description, tools e propósito estão no modelo A.

**Classe:** DESCARTAR.

---

## 8. Matriz comparativa

Legenda de impacto: B baixo, M médio, A alto. Qualitativo.

| Componente | Tipo | Stack | Escreve código | Carga | Impacto | Classe |
|---|---|---|---|---|---|---|
| frontend-design | skill | agnóstica no texto | o principal, depois | sob demanda | M | ADAPTAR |
| frontend-developer | agent | React/Vue/Angular + defaults | sim | lista de agents | A | DESCARTAR |
| development/accessibility | skill | web | não, no texto | sob demanda | M | ADAPTAR |
| accessibility-auditor | skill | web | exemplos | sob demanda | M | DESCARTAR |
| react-ui-patterns | skill | React | exemplos | sob demanda | B/M | ADAPTAR |
| ui-ux-designer | agent | agnóstica | pede código na resposta | lista de agents | A | ADAPTAR ideias |
| web-design-reviewer | command | web | sim, no fluxo | manual | M | DESCARTAR veículo |
| ui-design-system | skill + script | tokens genéricos | gera arquivos | sob demanda | M | ADIAR |
| ui-ux-pro-max | skill + Python + CSV | default Tailwind | após busca | description ampla | A | DESCARTAR |
| premium-web-design | skill | React jsx | sim | gatilho amplo | A | DESCARTAR |
| theme-factory | skill + temas | artefato | aplica tema | sob demanda | M | DESCARTAR |
| web-design-guidelines | skill | web | não | fetch remoto | B | DESCARTAR |
| tailwind-design-system | skill + playbook | Tailwind | sim | sob demanda | M | ADIAR |
| shadcn | skill | shadcn/Tailwind | CLI | `npx` no corpo | A | ADIAR |
| react-best-practices | skill + rules | React/Next | não | sob demanda | M/A | ADIAR |
| figma-implement-design | skill | Figma MCP | sim | MCP ausente | M | ADIAR |
| accessibility-tester (accessibility/) | agent | web | declara que não | lista + npx | A | ADIAR procedimento |
| ux-researcher | agent | pesquisa | não | lista | A | ADIAR |
| MCPs Playwright do catálogo | MCP | browser | n/a | instalação | A | DESCARTAR |

---

## 9. Mapa de sobreposição

```
Direção visual
  frontend-design ------------------+
  premium-web-design ---------------+--> identidade / estética
  ui-ux-pro-max --------------------+
  theme-factory --------------------+
  ui-designer (agent) --------------+

Sistema visual existente
  tokens / componentes do projeto --+
  ui-design-system (gera do zero) --+--> design system
  tailwind-design-system -----------+
  shadcn ---------------------------+
  docs/DESIGN_SYSTEM.md (candidato)-+

UX e estados
  react-ui-patterns ----------------+
  form-cro -------------------------+--> fluxo, formulário, vazio, erro
  frontend-design (copy) -----------+
  ui-ux-designer -------------------+

Acessibilidade
  development/accessibility --------+
  accessibility-auditor ------------+
  accessibility-tester (x2) --------+--> WCAG / teclado / contraste
  web-accessibility-checker --------+
  web-quality-audit (fatia a11y) ---+

Revisão visual
  web-design-reviewer --------------+
  ui-ux-designer -------------------+--> inspeção / crítica
  screenshot-* ---------------------+
  Playwright MCP (já na IDE) -------+

Implementação frontend
  agente principal -----------------+
  frontend-developer ---------------+--> código de UI
  expert-react-frontend-engineer ---+
  skills React/Next/Tailwind -------+

Engenharia / qualidade / teste / segurança
  code-reviewer (0.3.3) ------------+
  architecture (0.3.2) -------------+--> não duplicar
  test-design / Playwright (0.3.4) -+
  secure-coding (0.3.5) ------------+
```

Sobreposição nativa:

| Necessidade | Já existe | Externo redundante |
|---|---|---|
| Isolar pesquisa | subagent `explore` | pipeline screenshot-* |
| Docs de biblioteca | Context7 | agents que “conhecem React 19” de memória |
| Browser | Playwright MCP e browser da IDE | MCPs `npx` do catálogo |
| Revisão de diff | futuro `code-reviewer` | `frontend-developer` revisando a si mesmo |
| Evidência de teste | suíte do projeto + política 0.3.4 | screenshot como gate |

O que a IDE **não** substitui: um procedimento versionado para ler a identidade existente, propor direção proporcional, cobrir estados de UI e revisar acessibilidade sem declarar conformidade.

---

## 10. Riscos e incompatibilidades

1. **Estética universal.** `premium-web-design`, `theme-factory`, `ui-ux-pro-max` e trechos de `ui-ux-designer` impõem fonte, paleta ou estrutura. Produto com identidade própria seria redesenhado sem pedido.
2. **Novidade acima de uso.** Hero obrigatório, motion, 3D, scroll horizontal e desktop-first quebram ferramenta interna e fluxo frequente.
3. **Melhoria visual alterando regra.** Agent implementador com Write pode mudar contrato, campo obrigatório ou navegação ao “simplificar” a tela.
4. **Cópia literal de agent Claude.** `tools` com nomes Claude, `model: sonnet`, `context-manager`, JSON de progresso. Allowlist não validada nesta IDE.
5. **Description inflada.** `frontend-developer`, `ui-ux-designer`, `ui-designer`, `ux-researcher`, `accessibility-tester`, `ui-ux-pro-max`.
6. **Colisão de nomes.** Dois `accessibility-tester`; dois `react-best-practices`; `frontend-developer` em `cli-tool` e em `.claude/agents/`.
7. **Stack como dependência.** Tailwind, shadcn, React, Next.js, Vite, pnpm. O framework só usa o que o projeto já tiver.
8. **Design system prematuro.** Gerador de tokens e playbook Tailwind completo para projeto de uma tela.
9. **Persona sem pesquisa.** `persona_generator.py` com arquétipos prontos.
10. **Fetch remoto de guidelines.** Review irreproduzível.
11. **MCP extra e `npx`.** Playwright do catálogo, shadcn CLI, axe global, Lighthouse via npx.
12. **Figma token e OAuth.** `design-to-code` pede personal access token. Fora das restrições.
13. **Sessão autenticada.** Review em produção ou com cookie real. A Fase 0.3.4 já restringiu.
14. **Screenshot como prova.** Layout “parece certo” numa viewport; teclado, leitor de tela e regra de negócio ficam de fora.
15. **WCAG desatualizado ou conformidade declarada.** Skills em 2.1; agents que prometem AA/EAA/ADA.
16. **ARIA no lugar de HTML nativo.** Exemplos que reconstroem botão com `div`.
17. **`data-testid` como seletor preferido.** Enfraquece verificação pelo nome acessível.
18. **Performance no agent de frontend.** Duplicaria a auditoria futura.
19. **Gatilho amplo.** `ui-ux-pro-max` e `premium-web-design` disparam em verbos genéricos (`build`, `professional`).
20. **Licenças mistas.** Apache-2.0 em `frontend-design`; CC-BY em `ui-ux-designer`; MIT no restante. Cópia exige aviso.
21. **Scripts não executados.** Geradores Python e `analyze.sh` lidos, não rodados.
22. **Herança MCP.** Default da CLI é herdar todos. Revisor de UI pode receber Playwright sem necessidade; `mcpInheritance` não foi validado na IDE.

---

## 11. Componentes recomendados

Nada disto será implementado nesta fase.

### 11.1 O que não fazer

- Não copiar `frontend-design`, `frontend-developer` nem qualquer pasta do catálogo para `.agents/skills/` ou `.cursor/agents/`.
- Não instalar `ui-ux-pro-max`, shadcn, Figma MCP, axe, Lighthouse nem Playwright extra.
- Não criar skill por tema miúdo (tipografia, cor, formulário, dashboard, tokens).
- Não colocar checklist visual em `AGENTS.md` ou rule `alwaysApply`.
- Não exigir `docs/DESIGN_SYSTEM.md` em todo projeto.
- Não declarar WCAG nem qualidade visual com base em skill ou screenshot.

### 11.2 Skills próprias, depois da aprovação

Fundir ideias úteis em **três skills** pequenas, em `.agents/skills/`:

1. **Direção visual e UX** — origem: `frontend-design` + estados de `react-ui-patterns` + fluxo de inspeção de `web-design-reviewer` + critérios de usabilidade. Independente de stack. Lê o sistema existente primeiro.
2. **Acessibilidade** — origem: `development/accessibility`, atualizada para WCAG 2.2, sem instalação, sem declaração de conformidade.
3. **Revisão de interface** (pode ser seção da skill 1 na primeira versão) — origem: ideias de `ui-ux-designer` e do command de review. Achados com evidência; sem implementar.

Engenharia React/Next/Tailwind: no máximo uma skill futura **condicional à stack detectada**, depois das skills agnósticas. Não agora.

### 11.3 Subagent

Não criar `frontend-developer`.  
Não criar agent de acessibilidade na primeira leva.  
Avaliar **um** `frontend-reviewer` somente leitura, description curta, só depois de existirem as skills e de haver tarefa real de UI. Se a skill de revisão bastar, o agent fica dispensável.

### 11.4 Onde cada responsabilidade vive

| Responsabilidade | Onde | Quando entra |
|---|---|---|
| Não redesenhar sem ler o existente; review visual não é padrão; evidência | `AGENTS.md` curto, quando essa fase chegar | Sempre |
| Convenção local de UI de um diretório | rule `.mdc` por glob, só se `AGENTS.md` não bastar | Ao ler o glob |
| Identidade, tokens, componentes do produto | `docs/DESIGN_SYSTEM.md` candidato, ou o arquivo que o projeto já tiver | Só em tarefa de UI |
| Plano da mudança visual | `docs/trabalho/TAREFA_ATUAL.md` | Tarefa com vários passos |
| Procedimento de design, UX, a11y | skills sob demanda | Quando a tarefa afetar interface |
| Lint, axe, Lighthouse, testes | ferramentas **já** configuradas no projeto | Execução explícita |
| Inspeção renderizada | Playwright MCP já disponível | Critérios da seção 16 |
| Regressão visual versionada | suíte do projeto, se existir | Fase de testes / projeto real |

---

## 12. Estratégia de design e UX

Princípios para o framework, independentes de estética:

1. **Compreender antes de propor.** Ler telas, rotas, componentes, tokens, copy e fluxo atuais. Sem isso, qualquer paleta nova é chute.
2. **Propósito e público.** Ferramenta interna, landing, checkout e painel analítico não compartilham a mesma densidade nem o mesmo tom.
3. **Hierarquia a serviço da tarefa.** A ação principal é óbvia. Decoração não compete com o conteúdo.
4. **Continuidade.** Reutilizar componente, espaçamento e tipo existentes. Peça nova só quando a existente não cobre o caso.
5. **Uma direção, justificada.** Decisão relevante (mudar navegação, criar padrão novo, alterar densidade) registra o motivo no arquivo da tarefa.
6. **Sem estética de catálogo.** Não impor fonte, gradiente, card, ilustração ou motion. Também não proibir o que o produto já usa com intenção.
7. **UX não é pele.** Avaliar arquitetura da informação, clareza das ações, prevenção de erro, feedback, estados, confirmação destrutiva, formulário, busca, filtro, paginação, mobile e tarefa recorrente.
8. **Estados obrigatórios em fluxo com dado remoto.** Carregando, vazio, erro, sucesso. Spinner não substitui conteúdo já disponível.
9. **Formulário.** Label visível, erro junto ao campo, valor preservado, ação destrutiva confirmada. CRO não remove campo exigido pelo negócio.
10. **Fluxo atual primeiro.** Mapear o caminho feliz e as falhas antes de redesenhar. Melhoria visual não altera regra de negócio nem contrato sem aprovação.
11. **Mobile como restrição de uso**, não como app nativo. Viewport estreita, alvo de toque, sem scroll horizontal acidental. `mobile-design` nativo fica adiado.
12. **Proporção.** Ajuste de copy ou espaçamento local não dispara redesenho nem revisão completa.

O agente principal implementa. A skill orienta. A revisão, quando houver, não reescreve a tela.

---

## 13. Estratégia de design systems

1. **Detectar o que já existe.** Procurar tokens CSS, tema Tailwind, biblioteca de componentes, Storybook, Figma só se o projeto apontar, e qualquer `DESIGN_SYSTEM` ou guia de marca em `docs/`.
2. **Respeitar e estender.** Cor, tipo, raio, sombra e variante novas entram no sistema existente. Não criar segundo sistema paralelo.
3. **Documento enxuto sob demanda.** `docs/DESIGN_SYSTEM.md` é nome candidato. Conteúdo mínimo quando fizer sentido: propósito, tokens em uso, componentes principais, estados, o que não fazer. Sem catálogo de 40 páginas.
4. **Quando não criar.** Protótipo, tela única, script interno, ou produto que ainda não repetiu padrão. Nesse caso, o plano da tarefa basta.
5. **Quando criar ou atualizar.** Terceira repetição do mesmo padrão; mais de uma pessoa ou sessão mexendo na UI; tema claro/escuro; biblioteca compartilhada.
6. **Gerador automático adiado.** `ui-design-system` e `--design-system` de `ui-ux-pro-max` inventam paleta. Só reconsiderar com marca definida e pedido explícito.
7. **Stack.** Tokens podem ser CSS custom properties, tema Tailwind ou equivalente do projeto. Tailwind e shadcn não são requisito do framework.
8. **Consulta.** A skill de UI lê o documento do projeto se ele existir. `AGENTS.md` não carrega o design system inteiro.

---

## 14. Estratégia de acessibilidade

Referência técnica: **WCAG 2.2**. A skill adaptada deve cobrir, no mínimo:

- HTML semântico e nome acessível.
- Teclado, ordem de foco, foco visível (incluindo 2.4.11 quando aplicável), sem armadilha.
- Contraste de texto e de componente.
- Label, instrução e erro de formulário anunciável (`aria-invalid`, texto, foco no primeiro erro).
- Texto alternativo; decorativo com `alt=""`.
- ARIA só quando o nativo não bastar.
- Alvo de interação (2.5.8 como mínimo normativo; toque confortável quando o produto for mobile).
- `prefers-reduced-motion`.
- Zoom e refluxo.

Três camadas, sem misturar:

| Camada | O que faz | O que não faz |
|---|---|---|
| Recomendação | Skill e revisão de código | Não prova conformidade |
| Automatizada | axe, Lighthouse ou equivalente **já** no projeto | Não cobre teclado real nem leitura de tela |
| Manual | Teclado, foco, zoom, leitor quando o risco pedir | Não é padrão em typo de CSS |

Regras:

- Não instalar ferramenta de a11y.
- Não declarar “WCAG 2.2 AA conforme” sem evidência das três camadas no escopo avaliado.
- Achado cita critério quando souber; incerteza fica explícita.
- `code-reviewer` aponta falha óbvia no diff (botão sem nome, input sem label). Auditoria ampla fica na skill de a11y.
- Playwright pode fazer checagem pontual de nome, foco e teclado. Isso não substitui leitor de tela.

As skills lidas nesta fase estão majoritariamente em WCAG 2.1. A adaptação precisa incluir os critérios novos relevantes a UI web e remover 4.1.1 como se ainda fosse requisito da 2.2.

---

## 15. Proposta de integração com Playwright MCP

O MCP já está configurado. Esta fase não o utilizou. Não instalar os JSON de `mcps/browser_automation/`.

### 15.1 Quatro usos, alinhados à Fase 0.3.4

| Uso | Ferramenta | Versionado? | Prova de qualidade? |
|---|---|---|---|
| Inspeção visual assistida | snapshot + screenshot MCP | não, salvo anexo na evidência da tarefa | não |
| Exploração funcional | navegação, clique, formulário, console | não | só evidência pontual da sessão |
| Checagem pontual de a11y | snapshot de acessibilidade, teclado, foco | não | parcial |
| Regressão / E2E | suíte do repositório | sim | sim, se executada |

Screenshot nítido e clique bem-sucedido **não** fecham a tarefa.

### 15.2 O que o MCP pode fazer no fluxo futuro

1. Abrir a UI local já em execução.
2. Capturar a tela nas viewports combinadas (por exemplo 375, 768, 1280).
3. Navegar o fluxo alterado.
4. Preencher formulário com dado fictício de teste.
5. Observar overflow, sobreposição, corte de texto, estado vazio, erro e loading.
6. Ler mensagens de console.
7. Exercitar teclado no fluxo alterado.
8. Comparar o observado com o plano e com o sistema visual.

### 15.3 O que o MCP não faz

- Não substitui lint, tipo, teste versionado nem revisão de código.
- Não autoriza produção, credencial real nem ação destrutiva com efeito externo.
- Não mede leitor de tela.
- Não prova ausência de regressão em tela não visitada.
- Não justifica MCP adicional.

### 15.4 Política

- Ambiente: local ou teste autorizado. Sem dado real.
- Browser da IDE e `user-Playwright` seguem a mesma política de evidência.
- Revisor de UI só usa browser se a IDE honrar herança MCP e a tarefa for de interface. Até lá, o agente principal faz a inspeção.
- Registrar URL sem segredo, viewports, o que foi visto e a limitação: “inspeção pontual, não suíte”.
- `cursor-ide-browser` e Playwright MCP são superfícies diferentes; a restrição desta fase valeu para as duas: nenhum browser foi aberto.

---

## 16. Critérios de acionamento

Proporcionais ao impacto visual e funcional. Alteração que não afeta interface **não** dispara skill de UI, revisão visual nem Playwright.

### 16.1 Não acionar

- Typo, comentário, teste, backend, migration, contrato sem mudança de tela.
- Ajuste de copy sem mudança de fluxo.
- CSS local que só corrige valor já existente, sem novo padrão.
- Pedido só de explicação.

### 16.2 Acionar a skill de direção visual e UX, sem subagent

- Tela, componente ou fluxo novo.
- Mudança de layout, hierarquia, navegação ou formulário.
- Novo estado de carregamento, vazio ou erro.
- Uso de componente existente em contexto novo.

### 16.3 Acionar também a skill de acessibilidade

- Componente interativo novo ou alterado.
- Formulário, modal, menu, tabela operável.
- Mudança de cor, tipo ou foco.
- Pedido explícito de a11y.

### 16.4 Acionar inspeção Playwright

Qualquer um destes, com ambiente local ou de teste autorizado:

- Mudança visível de layout ou fluxo.
- Formulário ou navegação alterados.
- Suspeita de quebra responsiva.
- Necessidade de ver loading, vazio ou erro renderizados.

Não acionar para mudança só de código sem efeito renderizado, nem sem URL disponível.

### 16.5 Acionar subagent de revisão de interface, se existir

Qualquer um destes:

- Redesenho de tela principal ou de fluxo crítico.
- Introdução de padrão visual novo.
- Mudança de navegação ou de arquitetura da informação.
- Superfície usada por público amplo ou tarefa frequente, com risco de regressão de uso.
- Divergência entre o plano visual e o que foi implementado.

Não acionar em paralelo com `architect-reviewer` e `code-reviewer` por padrão. Encadear só se o risco de cada um for verdadeiro.

### 16.6 Aprovação humana

Pedir aprovação antes de implementar quando:

- a mudança alterar regra de negócio, contrato, campo obrigatório ou permissão;
- houver redesenho de identidade ou substituição do design system;
- a revisão apontar P0/P1 de uso ou acessibilidade;
- o usuário ainda não tiver escolhido entre direções visuais distintas.

### 16.7 Proporção

| Impacto | Skill UI/UX | Skill a11y | Playwright | Subagent | Aprovação |
|---|---|---|---|---|---|
| Nenhum na interface | não | não | não | não | não |
| Local, padrão existente | sim, curta | se interativo | se houver URL e dúvida visual | não | não, salvo regra do usuário |
| Fluxo ou tela nova | sim | sim | sim, se ambiente ok | só se crítico | se mudar regra ou identidade |
| Redesign | sim | sim | sim | sim, se o agent existir | sim |

---

## 17. Integração com os componentes anteriores

Nomes abaixo são candidatos ainda não implementados.

| Componente | Relação com frontend, UX e a11y |
|---|---|
| task-planning | Aceitação de UI inclui estados, viewport e o que não redesenhar; plano no arquivo da tarefa |
| task-tracking | Progresso cita o que foi visto no browser, sem transformar isso em suíte |
| architecture | Fronteira de dados e contrato **antes** da pele; UI não redefine API |
| architect-reviewer | Escala se a mudança de UI esconder mudança de contrato ou de módulo |
| code-reviewer | Diff: componente inchado, estado inadequado, erro de API engolido, falha óbvia de a11y; não faz crítica estética completa |
| test-design | Cenários de fluxo, vazio, erro, teclado; seletores por papel quando possível |
| test-runner | Executa suíte existente; browser versionado só se o projeto já tiver |
| quality-gate | Evidência: lint do projeto, testes, inspeção pontual registrada, revisão se o critério disparou; “não executado” ≠ aprovado |
| secure-coding | XSS em renderização, URL, upload de imagem; a11y não relaxa sanitização |

Rules:

- **Permanente:** no máximo uma frase — mudança de UI lê o existente; review visual não é padrão; screenshot não é prova.
- **Condicional por glob:** por exemplo `**/*.{tsx,jsx,vue,svelte,css}` só se `AGENTS.md` não bastar. Não colocar o checklist WCAG em `alwaysApply`.

Skills sob demanda: direção visual/UX, acessibilidade, revisão de interface. Sem skill por widget.

Delegação: pesquisa ampla de código continua no `explore` nativo. Revisão de UI, se existir, é um agent só.

---

## 18. Proposta de validação empírica futura

Somente depois da adaptação e da aprovação. Esta fase não executa nada disso.

1. Descoberta e invocação das skills novas na IDE, no rigor da Fase 0.2.
2. Tarefa trivial de backend: skills de UI **não** disparam.
3. Tarefa de UI em produto **com** identidade existente: o agente lê o sistema e não inventa paleta.
4. Tarefa de UI em produto **sem** sistema: plano curto, sem design system completo.
5. Formulário: label, erro, confirmação destrutiva; Playwright local com dado fictício, se autorizado.
6. Viewport estreita e larga; console; estado vazio e de erro.
7. Teclado no fluxo alterado; registrar o que **não** foi testado (leitor de tela).
8. Confirmar que screenshot sozinho não gera “qualidade comprovada”.
9. Se houver subagent: description curta; teste de `tools` / `disallowedTools`; `mcpInheritance`; tarefa trivial não delega.
10. Recusar declaração WCAG sem as três camadas.

Ambiente: repositório de ensaio, servidor local, sem credencial real.

---

## 19. Ordem sugerida de implementação

Somente após aprovação humana. A Fase 0.3.7 não começa agora.

1. Frases curtas em `AGENTS.md` (quando essa fase chegar): UI lê o existente; review visual proporcional; screenshot não é prova; não impor estética.
2. Adaptar a skill de direção visual e UX a partir de `frontend-design`, com estados de `react-ui-patterns` e leitura obrigatória do sistema existente. Apache-2.0 e origem registradas.
3. Adaptar a skill de acessibilidade a partir de `development/accessibility`, com WCAG 2.2, três camadas e sem instalação.
4. Documentar a política Playwright da seção 15, alinhada à Fase 0.3.4.
5. Template curto opcional para plano visual no arquivo da tarefa; `docs/DESIGN_SYSTEM.md` só como candidato, não como arquivo obrigatório do framework.
6. Integrar critérios da seção 16 a `task-planning`, `code-reviewer`, `test-design` e `quality-gate`.
7. Exercitar numa tarefa trivial (não dispara) e numa tarefa de UI (dispara skill; Playwright só com ambiente).
8. Só então decidir se um `frontend-reviewer` somente leitura agrega, e testar isolamento na IDE.
9. Reavaliar skills de stack, Figma, pesquisa com usuário e performance quando um projeto real pedir.
10. Manter descartados: `frontend-developer`, `premium-web-design`, `ui-ux-pro-max`, `theme-factory`, commands, MCPs extras, pipeline de screenshots, agents implementadores.

A ordem pressupõe as aprovações das fases 0.3.1 a 0.3.5.

---

## 20. Limitações da auditoria

1. A CLI `grok` continua ausente. Allowlist de tools, `permissionMode` e `mcpInheritance` não foram revalidados nesta IDE.
2. Context7 descreve principalmente a CLI. Rules `.mdc` e agents `.cursor/agents/` vêm da Fase 0.2. Foram feitas três consultas `query-docs` (skills/`AGENTS.md`, agents, rules).
3. Scripts, commands, geradores Python e CSVs foram lidos e não executados.
4. O navegador e o Playwright MCP não foram usados, por restrição desta fase. Nenhuma qualidade visual foi observada em renderização.
5. A busca foi seletiva. Componentes de UI com nomes opacos, ou skills de frontend fora das pastas lidas, podem ter ficado de fora.
6. Bytes não são tokens.
7. `frontend-design/LICENSE.txt` é Apache-2.0 sem copyright preenchido; o upstream original da skill não foi clonado.
8. `ui-ux-designer` declara CC BY 4.0; o repositório da autora não foi clonado.
9. WCAG 2.2 foi usado como referência pedida pela fase; o texto normativo da W3C não foi rebaixado de novo nesta sessão. As skills do catálogo estão defasadas em 2.1.
10. Afirmações legais (ADA, Section 508, EAA) nos agents de acessibilidade **não** foram validadas.
11. `CHANGELOG.md` do Cursor Code ainda descreve só a Fase 0.2; as auditorias 0.3.x estão em `docs/`.
12. `premium-web-design` (60 KB) e `expert-react-frontend-engineer` (24 KB) não foram lidos linha a linha até o fim; a classificação usa frontmatter, gatilho, restrições de stack e trechos de processo suficientes para DESCARTAR.
13. Aplicabilidade a React, Next.js, Vue, Tailwind e shadcn foi avaliada por existência e acoplamento, não por execução nessas stacks.
14. Esta auditoria não mede qualidade empírica das skills em sessão real.
15. Não há componente maduro e agnóstico de stack para dashboard, busca/filtro/paginação ou design tokens. A lacuna ficou registrada; o framework deverá cobri-la na skill própria, sem inventar um componente externo inexistente.

---

## Encerramento

A Fase 0.3.6 está concluída no nível de auditoria. Nenhum componente foi instalado. Nenhum navegador foi aberto. A Fase 0.3.7 não foi iniciada. Aguardo aprovação.
