# Changelog

O formato segue a ideia de [Keep a Changelog](https://keepachangelog.com/). Ainda não há versão publicada.

## [Unreleased]

### Fase 0.4.3.1 — Protocolo experimental

- Preparado o protocolo de validação empírica em `docs/PROTOCOLO_VALIDACAO_EMPIRICA.md`.
- Mapeados os experimentos E1–E18 e os complementares C1–C4, sem execução comportamental.
- Distinguida documentação da CLI e comportamento já comprovado na IDE.
- Definidos isolamento, controles, evidências, participação humana, segurança experimental e limpeza.
- Nenhum componente definitivo foi criado. A Fase 0.4.3.2 não foi iniciada neste registro.

### Fase 0.4.2 — Arquitetura

- Registrada a arquitetura proposta da v1 em `docs/ARQUITETURA_CURSOR_CODE_V1.md`.
- Mantidos o Modelo A, 17 skills e 4 subagents condicionais.
- Definidos contratos de skills, subagents, `AGENTS.md`, rules, continuidade, aprovação e Quality Gates.
- Distribuição prevista por cópia manual controlada. Manifesto completo adiado.
- Licença própria permanece pendente. Nenhum componente definitivo foi implementado.

### Fase 0.4.1 — Consolidação dos componentes

- Consolidado o inventário da v1 em `docs/CONSOLIDACAO_COMPONENTES_V1.md`.
- Aprovadas 17 skills: 2 CORE e 15 DOMAIN.
- Mantidos 4 subagents como CONDICIONAL, dependentes de validação de isolamento.
- Consolidados `task-tracking` em `task-planning`, TDD em `test-design` e revisão visual em `frontend-design`.
- Nenhum skill, subagent, rule ou `AGENTS.md` definitivo foi criado.

### Fase 0.3.8 — Orquestração e workflows

- Persistida a auditoria em `docs/AUDITORIA_ORQUESTRACAO_WORKFLOWS.md`.
- Recomendado o Modelo A: orquestração pelo agente principal.
- Recusados orchestrator, skill always-on de workflow, hooks de gate e worktree como padrão.
- Definidas faixas de tarefa, matriz de roteamento, contrato de delegação e política de aprovação.

### Fase 0.3.7 — Performance e escalabilidade

- Persistida a auditoria em `docs/AUDITORIA_PERFORMANCE_ESCALABILIDADE.md`.
- Candidatos de performance e observabilidade avaliados sem impor vendor, k6 ou APM.

### Fase 0.3.6 — Frontend Design e UX

- Persistida a auditoria em `docs/AUDITORIA_FRONTEND_DESIGN_UX.md`.
- Candidatos de interface, acessibilidade e revisão visual avaliados sem skill de stack.

### Fase 0.3.5 — Segurança

- Persistida a auditoria em `docs/AUDITORIA_SEGURANCA.md`.
- Candidatos de secure coding, security review, threat modeling e segurança de agentes avaliados.
- Hook e prompt isolados não foram tratados como fronteira de segurança.

### Fase 0.3.4 — Testes automatizados

- Persistida a auditoria em `docs/AUDITORIA_TESTES_AUTOMATIZADOS.md`.
- Candidatos de desenho de testes, TDD e detecção de suíte avaliados sem instalar runner.

### Fase 0.3.3 — Qualidade de código

- Persistida a auditoria em `docs/AUDITORIA_QUALIDADE_CODIGO.md`.
- Candidatos de review, debugging e verificação antes de concluir avaliados.

### Fase 0.3.2 — Planejamento e arquitetura

- Persistida a auditoria em `docs/AUDITORIA_PLANEJAMENTO_ARQUITETURA.md`.
- Candidatos de arquitetura, banco, API e revisão arquitetural avaliados.

### Fase 0.3.1 — Context Engineering

- Persistida a auditoria em `docs/AUDITORIA_CONTEXT_ENGINEERING.md`.
- Candidatos de planejamento, tracking, handoff e memória avaliados.
- Memória externa e segundo sistema de estado foram recusados em favor de Markdown versionável.

## 2026-12-22 — Fase 0.2 encerrada

- Persistida a auditoria documental em `docs/AUDITORIA_GROK_BUILD.md`.
- Concluída a validação empírica da IDE em `docs/VALIDACAO_GROK_BUILD.md`.
- Confirmados descoberta de skills em `.agents/skills/`, `.grok/skills/` e `.cursor/skills/`.
- Confirmados agents em `.cursor/agents/` e `.grok/agents/`.
- Confirmado carregamento de `AGENTS.md` na raiz e de rules `.mdc` em `.cursor/rules/`, inclusive rules condicionais.
- Confirmadas invocação automática de skill catalogada e invocação manual pelo menu de comandos.
- `.grok/rules/` não carregou nesta IDE.
- `grok inspect` indisponível; a CLI oficial não foi instalada.
- Layout aprovado: `.agents/skills/`, `.cursor/agents/`, `.cursor/rules/`, `AGENTS.md`, `docs/`, `templates/`, `scripts/`.
- `.grok/` não é estrutura definitiva neste momento.
- Sondas temporárias da validação removidas. Relatórios de auditoria e validação preservados.
- Marcadores de teste não restam em arquivos definitivos.
