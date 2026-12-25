---
name: session-handoff
description: Cria ou retoma handoff de sessão em docs/handoffs/, apontando para docs/trabalho/TAREFA_ATUAL.md. Use somente por invocação manual em pausa real, troca de sessão ou pedido explícito de passagem. Não use ao fim de tarefa trivial na mesma sessão nem para recopiar o plano.
disable-model-invocation: true
user-invocable: true
metadata:
  origin-repo: claude-code-templates
  origin-commit: "51690ba21b6836720b2943f916703c399cfc338e"
  origin-paths: "cli-tool/components/skills/enterprise-communication/session-handoff/"
  origin-license: MIT
  reuse-class: ADAPTAR
  cursor-code-license: pending
  adaptation: "Invocacao manual; destino docs/handoffs/; aponta para TAREFA_ATUAL.md; sem scripts, evals ou .claude/handoffs/."
---

# Session handoff

Passagem entre sessões. O handoff referencia a tarefa. Não substitui `docs/trabalho/TAREFA_ATUAL.md`. Não depende de compactação nativa nem de memória proprietária.

Invocação: manual, pelo menu `/` ou pedido explícito. `disable-model-invocation: true` impede acionamento automático pelo modelo. Compatibilidade observada na IDE: skill manual some do catálogo do modelo e permanece invocável pelo menu. Digitar o nome sem o menu anexar a skill não comprova carregamento.

## Quando aplicar

- Pedido explícito de handoff, pausa ou retomada.
- Troca de sessão ou de pessoa, com tarefa acompanhada.

## Quando não aplicar

- Fim de tarefa trivial na mesma sessão.
- Cada micro-passo.
- Typo ou pergunta teórica.

## Entradas

- `docs/trabalho/TAREFA_ATUAL.md`.
- `templates/handoff.md`.
- Handoff anterior em `docs/handoffs/`, se houver.
- `git status` resumido, se útil para divergência. Sem segredo.

## Procedimento

Escolha o modo: CREATE ou RESUME.

### CREATE

1. Confirme que existe tarefa acompanhada. Se a tarefa for simples e não houver arquivo, não crie handoff automático.
2. Leia `docs/trabalho/TAREFA_ATUAL.md`. Não recopie plano, progresso e evidências integrais.
3. Grave `docs/handoffs/AAAA-MM-DD-<slug>.md` a partir de `templates/handoff.md`.
4. Registre somente o necessário para continuidade:
   - objetivo;
   - estado atual;
   - bloqueios;
   - próxima ação, copiada da tarefa;
   - referências pertinentes;
   - limitações de autorização.
5. Recuse credencial, token, `.env` e qualquer segredo.
6. Informe o caminho do handoff e a próxima ação registrada.

### RESUME

1. Localize o handoff pertinente em `docs/handoffs/`. Leia-o por completo.
2. Leia `docs/trabalho/TAREFA_ATUAL.md`. O arquivo da tarefa prevalece sobre o handoff.
3. Confira Git de forma resumida. Se o arquivo da tarefa e o Git divergirem, pare e reconcilie.
4. Recupere objetivo, estado, bloqueios, próxima ação e limites de autorização.
5. Recuperar contexto **não** autoriza executar ação grave.
6. Continue só dentro do escopo já autorizado.

## Saídas

- CREATE: arquivo em `docs/handoffs/` apontando para a tarefa.
- RESUME: contexto recuperado, sem autorização nova.

## Limites

- Não duplicar integralmente o plano.
- Não registrar segredo.
- Não incorporar scripts externos.
- Não spawnar subagent.
- Não tratar handoff como nova aprovação.

## Falhas

- Tarefa atual ausente em pausa de trabalho acompanhado: registre o bloqueio; não invente um segundo tracker.
- Handoff com segredo: não grave; remova o trecho e registre a omissão.
- Handoff obsoleto ou divergente: reconcilie com a tarefa e o Git antes de seguir.
- Skill não anexada pelo menu: leia este arquivo pelo caminho `.agents/skills/session-handoff/SKILL.md` somente após invocação manual explícita.

## Origem

Classe ADAPTAR.

- Licença dos componentes externos: MIT geral do repositório de origem, Copyright (c) 2025 Daniel (San) Ávila. A pasta não tem `LICENSE` próprio.
- Obrigações de atribuição: preservar o aviso MIT e o copyright do material reaproveitado, conforme `THIRD_PARTY_NOTICES.md`.
- Conteúdo reaproveitado: modos criar/retomar; checklist de passagem; recusa de segredo.
- Contribuição autoral do Cursor Code: invocação manual, destino `docs/handoffs/`, ponteiro para a tarefa, regra “recuperar ≠ autorizar” e continuidade independente de compactação.
- Licença própria do Cursor Code: pendente. Este arquivo não declara MIT para a contribuição autoral.
