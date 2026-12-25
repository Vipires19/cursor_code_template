---
name: task-planning
description: Planeja tarefa moderada ou complexa e registra o estado em docs/trabalho/TAREFA_ATUAL.md. Use quando houver vários passos, requisito ambíguo, risco médio ou alto, pausa, mais de uma sessão, aprovação pendente ou mudança de escopo. Não use em typo, ajuste local óbvio, pergunta teórica ou leitura sem mudança.
metadata:
  origin-repo: claude-code-templates
  origin-commit: "51690ba21b6836720b2943f916703c399cfc338e"
  origin-paths: "cli-tool/components/skills/productivity/concise-planning/SKILL.md; cli-tool/components/skills/productivity/planning-with-files/; cli-tool/components/skills/ai-maestro/planning/SKILL.md; cli-tool/components/skills/productivity/requirements-clarity/SKILL.md; cli-tool/components/skills/development/brainstorming/"
  origin-license: MIT
  reuse-class: CONSOLIDAR
  cursor-code-license: pending
  adaptation: "Um arquivo de tarefa; sem hooks, scripts, score 0-100, docs/prds ou tres arquivos na raiz."
---

# Task planning

Consolida plano curto, requisitos e acompanhamento em um único arquivo. Não carrega outras skills. Não duplica o `AGENTS.md`.

## Quando aplicar

- Tarefa moderada ou complexa.
- Vários passos, requisito vago, risco médio ou alto.
- Pausa, mais de uma sessão ou aprovação pendente.
- Retomada sem plano utilizável, ou mudança de escopo.

## Quando não aplicar

- Typo, texto, pergunta teórica ou ajuste local de comportamento já conhecido.
- Pedido explícito para não planejar, se a tarefa continuar simples e de baixo risco.

Tarefa simples não exige este procedimento nem `docs/trabalho/TAREFA_ATUAL.md`.

## Entradas

- Pedido do usuário e autorizações já dadas.
- `AGENTS.md`.
- `docs/trabalho/TAREFA_ATUAL.md`, se já existir.
- `templates/tarefa-atual.md`.
- `docs/DECISOES.md` somente se a tarefa tocar decisão estável.
- Código e documentos citados pelo pedido. Não varrer `docs/`. Não ler o README inteiro sem necessidade.

## Procedimento

1. Se `docs/trabalho/TAREFA_ATUAL.md` existir, leia-o antes de replanejar. Distinga retomada de início de nova tarefa, conforme o ciclo abaixo.
2. Leia o que o repositório já responde. Não pergunte o que o código, o pedido ou o arquivo da tarefa já esclarecem.
3. Classifique complexidade e risco. O risco prevalece sobre o tamanho.
4. Se o requisito estiver vago, esclareça só o que bloqueia: objetivo, dentro/fora de escopo, restrições e aceite. Faça no máximo 1–2 perguntas bloqueantes. Assuma o restante de forma explícita. Aplique YAGNI e KISS. Não use pontuação 0–100. Não crie PRD paralelo.
5. Defina escopo e exclusões.
6. Elabore plano proporcional:
   - abordagem em 1–3 frases;
   - passos atômicos, verbo no início, arquivos concretos quando possível;
   - pelo menos um passo de validação.
7. Registre critérios de aceite observáveis.
8. Grave ou atualize somente `docs/trabalho/TAREFA_ATUAL.md`, a partir de `templates/tarefa-atual.md`. Não crie `task_plan.md`, `findings.md`, `progress.md` nem outro tracker.
9. Durante a execução: releia o plano antes de decisão relevante; atualize progresso, evidências, bloqueios e próxima ação; registre erro e não repita a mesma ação falha.
10. Aponte skills seguintes pelo nome, sem carregá-las.

### Ciclo do arquivo

Há uma única fonte de verdade: `docs/trabalho/TAREFA_ATUAL.md`. Não crie tracker concorrente, banco de memória nem sistema de arquivamento.

| Momento | Ação |
|---|---|
| Criar | moderada/complexa; risco médio/alto; pausa; mais de uma sessão; aprovação pendente; e somente se não houver tarefa ativa ou pendente |
| Atualizar | plano, evidência, bloqueio, aprovação, próxima ação, escopo da mesma tarefa |
| Recuperar | início da tarefa acompanhada; retomada; dúvida de escopo |
| Encerrar | conclusão após evidência, ou aceite humano explícito; marcar o arquivo como encerrado; não apagar o registro sem pedido |

Tarefa encerrada: o objetivo foi cumprido com evidência, ou o responsável humano aceitou o encerramento incompleto ou bloqueado. Pausa, bloqueio e aprovação pendente **não** encerram a tarefa.

Retomada: o pedido continua o mesmo objetivo, o mesmo escopo ou a próxima ação já registrada. Atualize o arquivo existente. Não misture requisitos de outra tarefa.

Nova tarefa: o objetivo é outro e a tarefa anterior está encerrada, ou o humano autorizou explicitamente substituir uma tarefa ainda aberta. Antes de reescrever a fonte de verdade, preserve o registro relevante da tarefa anterior no relatório da entrega, no handoff se houver, ou no histórico Git. Depois atualize `TAREFA_ATUAL.md` só com a nova tarefa.

Não sobrescreva em silêncio uma tarefa ativa ou pendente. Se o arquivo ainda descreve trabalho aberto e o pedido parece outra tarefa, pare e peça confirmação.

Recuperar o arquivo não amplia autorização e não autoriza ação grave.

## Saídas

`docs/trabalho/TAREFA_ATUAL.md` com objetivo, escopo, restrições, autorizações, critérios de aceite, plano, progresso, evidências, bloqueios e próxima ação.

## Limites

- Não substitui ADR nem threat model.
- Não cria hooks, scripts de planejamento, banco de memória ou mecanismo proprietário.
- Não exige planejamento formal para tarefa simples.
- Description não garante seletividade. Se esta skill for acionada fora de escopo, ignore o procedimento e siga a tarefa.

## Falhas

- Arquivo da tarefa ilegível ou divergente do Git: pare e reconcilie. O arquivo manda no plano; o Git manda no código.
- Requisito ainda bloqueante após leitura do repositório: pergunte só o ponto bloqueante e registre a pendência.
- Template ausente: não invente outro tracker; registre o bloqueio.

## Origem

Classe CONSOLIDAR.

- Licença dos componentes externos: MIT geral do repositório de origem, Copyright (c) 2025 Daniel (San) Ávila. `brainstorming` também tem MIT próprio, Copyright (c) 2025 Jesse Vincent.
- Obrigações de atribuição: preservar os avisos MIT e os copyrights do material reaproveitado, conforme `THIRD_PARTY_NOTICES.md`.
- Conteúdo reaproveitado: plano curto; persistência em disco; critérios de aceite; fora de escopo; YAGNI/KISS; ler antes de perguntar.
- Contribuição autoral do Cursor Code: contrato de um único arquivo de tarefa, classificação de faixa, ciclo de vida e texto de integração.
- Licença própria do Cursor Code: pendente. Este arquivo não declara MIT para a contribuição autoral.
