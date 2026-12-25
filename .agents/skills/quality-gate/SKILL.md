---
name: quality-gate
description: Consolida verificações pertinentes e impede declarar concluído sem evidência observável. Use antes de entregar quando houver verificação obrigatória, mais de uma fonte de evidência ou risco médio ou alto. Não use em pergunta teórica ou leitura sem mudança. Em tarefa simples, o diff e a ferramenta já configurada bastam quando a política do AGENTS.md for suficiente.
metadata:
  origin-repo: claude-code-templates
  origin-commit: "51690ba21b6836720b2943f916703c399cfc338e"
  origin-paths: "cli-tool/components/skills/development/verification-before-completion/SKILL.md; cli-tool/components/skills/development/lint-and-validate/; cli-tool/components/skills/development/test-detect/SKILL.md"
  origin-license: MIT
  reuse-class: CONSOLIDAR
  cursor-code-license: pending
  adaptation: "Sem --fix, sem npx que baixe pacote, sem ALWAYS acusatorio; estados e P0-P3 originais da V1."
---

# Quality gate

Consolida evidência. Não é enforcement técnico. Não escreve teste. Não instala ferramenta. A política de conclusão continua no `AGENTS.md` e não depende só do acionamento desta skill.

## Quando aplicar

- Antes de declarar entrega, quando a verificação for obrigatória.
- Risco médio ou alto, ou mais de uma fonte (diff, lint, tipos, testes, revisão).
- Dúvida entre aprovado, reprovado, não executado, não aplicável e bloqueado.

## Quando não aplicar

- Pergunta teórica.
- Leitura sem mudança.
- Tarefa simples em que o diff e a ferramenta já configurada bastam.

## Entradas

- Critérios de aceite da tarefa, se houver `docs/trabalho/TAREFA_ATUAL.md`.
- Diff e arquivos alterados.
- Comandos e configs já existentes no projeto.
- `templates/quality-gate.md` como modelo, nunca como destino de resultado.

## Procedimento

1. Identifique o que precisa ser verdadeiro para a entrega. Aprovação de uma verificação não aprova a tarefa inteira.
2. Detecte ferramentas já configuradas. Não instale. Não use `npx` ou equivalente para obter pacote ausente.
   - Prefira o script do projeto (`npm test`, `pytest`, alvo de Makefile, job de CI, linter já configurado).
   - Procure configs existentes, por exemplo `package.json`, `pyproject.toml`, `pytest.ini`, `tsconfig`, eslint, `go.mod`, `Cargo.toml`.
   - Se várias suítes existirem, liste todas as pertinentes ao recorte. Não escolha só a primeira.
   - Se nada existir, registre NÃO EXECUTADO ou NÃO APLICÁVEL, conforme o caso.
3. Execute o comando fresco quando a verificação for obrigatória. Leia a saída. Confira o código de saída. Distinga exit exibido pelo comando e metadado interno da ferramenta.
4. Ausência de erro visível não é sucesso. Autodeclaração não basta. Resultado antigo não substitui verificação fresca quando a conclusão depende dela.
5. Registre, quando aplicável: verificação; comando; código de saída; resultado observável; limitações; achados; status.
6. Classifique cada verificação:
   - APROVADO
   - REPROVADO
   - NÃO EXECUTADO
   - NÃO APLICÁVEL
   - BLOQUEADO
7. Classifique achados em P0–P3.
   - P0 e P1 bloqueiam a entrega.
   - P2 corrige ou justifica.
   - P3 não bloqueia sozinho.
8. Verificação obrigatória NÃO EXECUTADA impede aprovação. NÃO EXECUTADO não é APROVADO.
9. Não altere teste para obter verde. Não execute `--fix` ou correção automática indiscriminada durante a consolidação.
10. Teto: duas rodadas de correção e nova verificação para o mesmo conjunto de P0/P1. Depois, BLOQUEADO e decisão humana.
11. Não grave resultados de execução em `templates/quality-gate.md`. Esse arquivo é modelo reutilizável e não deve ser sobrescrito.
    - Se a tarefa exigir artefato separado, use o template como modelo e grave o resultado em destino apropriado, conforme a arquitetura e o escopo autorizado.
    - Se não houver necessidade de artefato separado, registre as evidências no relatório da entrega e em `docs/trabalho/TAREFA_ATUAL.md`, quando esse arquivo existir e for pertinente.

## Saídas

Veredito da entrega: aprovado, reprovado, bloqueado ou incompleto com aceite humano explícito. Inclua limitações e o que ficou NÃO EXECUTADO.

## Limites

- Validação proporcional ao risco.
- Não transformar esta skill em barreira técnica.
- Não declarar aprovação integral com base em verificação parcial.
- Não carregar skills irmãs automaticamente.
- Description não garante seletividade.

## Falhas

- Ferramenta ausente: não instalar; marcar NÃO EXECUTADO ou BLOQUEADO; impedir aprovação se a verificação for obrigatória.
- Comando falhou: REPROVADO, com saída e código de saída.
- Evidência incompleta: não declarar concluído.
- Duas rodadas esgotadas com P0/P1 residual: bloquear e pedir decisão humana.

## Origem

Classe CONSOLIDAR. Não há skill `quality-gate` no catálogo externo.

- Licença dos componentes externos: MIT geral do repositório de origem, Copyright (c) 2025 Daniel (San) Ávila. As pastas `lint-and-validate` e `test-detect` não têm `LICENSE` próprio; a ausência de licença individual não foi tratada como ausência de MIT geral.
- Obrigações de atribuição: preservar o aviso MIT e o copyright do material reaproveitado, conforme `THIRD_PARTY_NOTICES.md`.
- Conteúdo reaproveitado: procedimentos de evidência, detecção de ferramenta já configurada e detecção de suíte, reescritos. Cópia literal substancial de `lint-and-validate` e `test-detect` não foi feita.
- Contribuição autoral do Cursor Code: política de estados, P0–P3, teto de rodadas e texto de integração.
- Licença própria do Cursor Code: pendente. Este arquivo não declara MIT para a contribuição autoral.
