---
name: architecture
description: Avalia decisões estruturais, alternativas e trade-offs. Use quando houver duas ou mais alternativas reais, mudança de fronteira ou decisão difícil de reverter. Não use em typo, bug local, detalhe trivial ou implementação já coberta por ADR aceito. Não carrega database-design nem api-design por associação.
metadata:
  origin-repo: claude-code-templates
  origin-commit: "51690ba21b6836720b2943f916703c399cfc338e"
  origin-paths: "cli-tool/components/skills/development/architecture/; cli-tool/components/skills/development/architecture-decision-records/SKILL.md"
  origin-license: MIT
  reuse-class: CONSOLIDAR
  cursor-code-license: pending
  adaptation: "Sem allowed-tools Claude; ADR em templates/adr.md ou docs/DECISOES.md; sem DDD, Clean Architecture, microsservicos, hexagonal, event-driven, C4 ou Kubernetes como padrao."
---

# Architecture

Decide desenho quando há mais de um caminho real. Prefere a solução mais simples que atenda aos requisitos. Não substitui `task-planning`. Não revisa diff de implementação. Não executa revisão por subagent.

## Quando aplicar

- Duas ou mais alternativas reais.
- Mudança de fronteira ou de responsabilidade entre módulos.
- Decisão difícil de reverter.
- Necessidade de registrar trade-off significativo.

## Quando não aplicar

- Typo, texto, comentário ou bug local com reprodução clara.
- Ajuste em um único módulo, sem mudar contrato, schema ou integração.
- Tarefa já coberta por ADR aceito e pelo plano atual.
- Pedido só de explicação, sem mudança de desenho.

## Entradas

- Requisitos funcionais e não funcionais da tarefa.
- Restrições técnicas já conhecidas no repositório.
- Arquitetura existente: módulos afetados e decisões em `docs/DECISOES.md`, se o arquivo existir.
- `templates/adr.md`, somente se a decisão justificar registro persistente.
- `docs/trabalho/TAREFA_ATUAL.md`, se houver tarefa acompanhada. Esta skill não grava um segundo plano.

## Procedimento

1. Leia o existente antes de propor mudança. Não redesenhe o sistema inteiro.
2. Esclareça requisitos e restrições só no que bloqueia a decisão. Não pergunte o que o repositório já responde.
3. Identifique fronteiras, responsabilidades, acoplamento e coesão no recorte da tarefa.
4. Compare alternativas reais, inclusive a mais simples. Para cada padrão candidato, pergunte: qual problema específico ele resolve; existe alternativa mais simples; a complexidade pode ser adiada.
5. Aplique DDD, Clean Architecture, microsserviços, arquitetura hexagonal, event-driven, C4 ou Kubernetes somente com necessidade concreta. Não os use como padrão.
6. Identifique trade-offs, impacto da mudança e riscos arquiteturais. Não invente números de escala, custo ou desempenho.
7. Se a decisão for significativa, registre com `templates/adr.md` em `docs/DECISOES.md` ou no ADR do projeto. ADR não é obrigatório para alteração trivial. Não altere ADR aceito: escreva outro que o substitua.
8. Peça aprovação humana se a decisão for difícil de reverter, cruzar contrato público, dados ou autenticação, ou se o usuário ainda não escolheu entre alternativas de impacto significativo.
9. Aponte `database-design` ou `api-design` pelo nome somente se a tarefa tocar persistência ou contrato. Não as carregue por associação.
10. Se o procedimento pedir o quadro de trade-off, leia somente `references/trade-offs.md`.

## Saídas

Alternativas, decisão proposta, trade-offs, riscos, necessidade de ADR ou de aprovação. Sem segundo tracker.

## Limites

- Não substitui `task-planning`, `database-design`, `api-design` nem `quality-gate`.
- Não impõe estilo arquitetural.
- Não carrega skills irmãs automaticamente.
- Description não garante seletividade. Se esta skill for acionada fora de escopo, ignore o procedimento e siga a tarefa.

## Falhas

- Requisitos ainda bloqueantes após leitura do repositório: pergunte só o ponto bloqueante.
- Decisão irreversível sem aprovação: pare e peça autorização explícita.
- `templates/adr.md` ausente quando o registro for necessário: registre o bloqueio; não invente outro formato paralelo.

## Origem

Classe CONSOLIDAR.

- Licença dos componentes externos: MIT geral do repositório de origem, Copyright (c) 2025 Daniel (San) Ávila. As pastas não têm `LICENSE` próprio.
- Obrigações de atribuição: preservar o aviso MIT e o copyright do material reaproveitado, conforme `THIRD_PARTY_NOTICES.md`.
- Conteúdo reaproveitado: leitura seletiva; simplicidade; trade-off; critério de quando registrar ADR; ciclo proposto/aceito/substituído.
- Contribuição autoral do Cursor Code: integração com `TAREFA_ATUAL.md`, destino do ADR, recusa de padrões impostos e fallback sem subagent.
- Licença própria do Cursor Code: pendente. Este arquivo não declara MIT para a contribuição autoral.
