# Changelog

O formato segue a ideia de [Keep a Changelog](https://keepachangelog.com/). Ainda não há versão publicada.

## [Unreleased]

## [0.5.0] - 2026-12-28

### Diagnóstico de projeto existente

- Nova skill autoral `project-health-check`. O agente principal diagnostica um projeto existente, registra achados com evidência e propõe roadmap priorizado, sem modificar a aplicação.
- A skill reutiliza o catálogo instalado conforme a relevância. Não cria agent, não introduz orquestrador e não carrega todos os especialistas.
- A abordagem de evidência, calibração e priorização referencia `technical-debt-auditor` no commit `51690ba21b6836720b2943f916703c399cfc338e`. A skill de origem não foi instalada e o texto não foi copiado. O command homônimo, voltado a métricas de entrega, não foi adotado. `deployment-procedures` permanece fora do catálogo.
- Saída na conversa. Relatório Markdown somente com autorização. Sem pontuação de saúde de 0 a 100.
- O diagnóstico não cria nem atualiza `docs/trabalho/TAREFA_ATUAL.md`, handoff ou relatório. Essa exceção ficou explícita em `AGENTS.md`, para não colidir com o registro de tarefa moderada.
- Catálogo: 18 skills e 4 agents. Versão `0.5.0`. Sem commit neste registro. Sem push.
- Licença própria continua pendente. A contribuição autoral não recebe MIT por este registro.
- Validação da entrega: `python3 scripts/validate_structure.py` exit 0, APROVADO, 18 skills e 4 agents; `python3 -m unittest tests.test_validate_structure -v` exit 0, 17/17 OK; `git diff --check` exit 0.

### Limpeza documental

- Confirmado o checkpoint da versão 0.4.1: `b6d01ddcabdc07f2fee053afbc55bde4936bcc9a`.
- Removidos da árvore atual os documentos exclusivamente históricos: auditorias, relatórios E1–E18, consolidações, protocolo empírico, roadmap antigo, validação da IDE da Fase 0.2 e a arquitetura proposta da v1.
- O histórico Git preserva esses arquivos. Não foi criada pasta de arquivo histórico no template.
- Criado `docs/ARQUITETURA.md` com a arquitetura implementada.
- `docs/DECISOES.md` passou a registrar só decisões vigentes.
- `README.md` descreve o template atual, uso em projeto novo e existente, skills, agents, validação e atualização.
- `CHANGELOG.md` consolidou as etapas históricas e preservou os registros das versões entregues.
- Aprendizados mantidos: subagents sem isolamento técnico comprovado; frontmatter não é fronteira de segurança; `description` não garante seletividade; quality gate é política comportamental; aprovação humana não substitui controles técnicos.
- Skills, agents, templates, scripts e testes técnicos foram preservados. Versão `0.4.2`. Sem commit neste registro. Sem push. A versão 0.5.0 não foi iniciada.
- Validação da limpeza: `python3 scripts/validate_structure.py` exit 0, APROVADO, 17 skills e 4 agents; `python3 -m unittest tests.test_validate_structure -v` exit 0, 17/17 OK; `git diff --check` exit 0.
- O validador passou a exigir `docs/ARQUITETURA.md`. Estado particular da tarefa não permanece no payload. `docs/trabalho/` e `docs/handoffs/` ficam com `.gitkeep`.

## [0.4.1] - 2026-12-27

### Correções pontuais da auditoria

- `code-reviewer` (agent): escopo do diff passa a considerar staged, unstaged, arquivos novos e o intervalo pedido; `HEAD~1` deixa de ser o padrão. Busca de segredo identifica ocorrência sem imprimir valor. Auditoria de dependência que consulta serviço externo exige autorização.
- `test-runner`: integração e E2E exigem ambiente de teste apropriado; sem banco de produção nem dado real; bloqueio quando a segurança do ambiente não puder ser confirmada. Removida a afirmação de isolamento por ausência de `Write`/`Edit`.
- `se-security-reviewer`: achados na conversa por padrão; relatório em arquivo somente com autorização. Removida a obrigação de gravar relatório após toda revisão.
- `accessibility`: removida a referência local a `web-quality-audit`, skill ausente do catálogo. A skill ausente não foi instalada.
- Documentação do consumidor: `AGENTS.md` passa a ter seção **Projeto**; `README.md` e `templates/agents-consumidor.md` descrevem projeto novo e existente sem sobrescrever instruções locais.
- `THIRD_PARTY_NOTICES.md`: textos MIT completos conferidos na origem `51690ba21b6836720b2943f916703c399cfc338e`; avisos Apache mantêm o copyright incompleto da origem; adaptações 0.4.1 registradas. Licença própria continua pendente.
- Versão `0.4.1`. Checkpoint local: `b6d01ddcabdc07f2fee053afbc55bde4936bcc9a`. Sem push.
- Validação da entrega: `python3 scripts/validate_structure.py` exit 0, APROVADO, 17 skills e 4 agents; `python3 -m unittest tests.test_validate_structure -v` exit 0, 17/17 OK; `git diff --check` exit 0.

## [0.4.0] - 2026-12-27

### Template — instalação em lote

- Checkpoint de partida: `6e1e4d049c21fc511175ff8cca66e7f23e2f45f8`. Sem push.
- Roadmap autoral suspenso. Skills de desenho autorais substituídas pelos originais `architecture`, `database-design` e `api-patterns`.
- Núcleo mantido: `task-planning`, `quality-gate`, `session-handoff`.
- Instaladas as skills originais aprovadas, com adaptações mínimas de compatibilidade. `observability-engineer` ficou pendente por licença.
- Instalados os agents `architect-reviewer`, `code-reviewer`, `test-runner` e `se-security-reviewer` em `.cursor/agents/`.
- Template: `README.md`, `CATALOGO.md`, `THIRD_PARTY_NOTICES.md`, `mcp.example.json` e `.env.example`.
- Validador atualizado para o catálogo efetivo. Versão `0.4.0`. Licença própria continua pendente.
- Descoberta em sessão nova: 16 skills automáticas em `.agents/skills/`; 4 subagents disponíveis para delegação; `session-handoff` permanece manual.
- Essa descoberta confirma o catálogo visível na IDE. Não comprova isolamento técnico dos subagents nem eficácia comportamental.
- Commit da versão: `f05e05732ce0e07d68c1e8e86ba94bbf8c21703f`.

## [0.3.0] - 2026-12-24

### Fase 3 — Arquitetura, banco de dados e API

- Implementadas as skills autorais `architecture`, `database-design` e `api-design`. Essas skills de desenho foram depois substituídas pelos originais na 0.4.0, após o checkpoint `6e1e4d049c21fc511175ff8cca66e7f23e2f45f8`.
- Validador estrutural passou a exigir as seis skills então vigentes. Versão `0.3.0`. Checkpoint G2: `165d1f57210008c7d28c0ccc9f4d831383c61760`. Sem push.

## [0.2.0] - 2026-12-24

### Fase 2 — Núcleo operacional

- Implementadas as skills `task-planning`, `quality-gate` e `session-handoff`.
- `task-planning` registra o estado em `docs/trabalho/TAREFA_ATUAL.md`.
- `quality-gate` consolida evidência com estados APROVADO, REPROVADO, NÃO EXECUTADO, NÃO APLICÁVEL e BLOQUEADO.
- `session-handoff` ficou manual, aponta para a tarefa e grava em `docs/handoffs/`.
- Versão `0.2.0`. Checkpoint G1: `46fe79791d4b1e832608f4ed49feeaf5b19fd222`. Sem push.

## [0.1.0] - 2026-12-24

### Fase 1 — Fundação

- Fundação: `AGENTS.md`, templates, `docs/DECISOES.md`, validador estrutural, testes, versão `0.1.0` e esqueleto de notices.
- Diretórios `.agents/skills/`, `.cursor/agents/`, `.cursor/rules/`, `docs/trabalho/` e `docs/handoffs/` preparados com `.gitkeep` onde o catálogo permanecia vazio.
- Checkpoint G0: `de60dd526ec8aadf640748fa3d62de121156a179`. Sem push.

## Histórico anterior às versões entregues

A Fase 0 definiu a proposta, auditou o Grok Build, consolidou componentes e executou os experimentos E1–E18 no laboratório. Os relatórios detalhados saíram da árvore atual na 0.4.2 e permanecem no histórico Git.

Aprendizados que seguem vigentes:

- Descoberta de skills em `.agents/skills/` e agents em `.cursor/agents/` foi observada na IDE.
- Nenhum experimento comprovou isolamento técnico de subagent.
- Frontmatter, `tools`, `permissionMode` e `mcpInheritance` não demonstraram fronteira de segurança.
- `description` não garantiu seletividade estável.
- Quality gate depende de evidência observável; política textual não é enforcement.
- Aceitação operacional não equivale a APROVADO formal.
- Continuidade passou a depender de arquivo de tarefa, sem compactação nativa como requisito.
