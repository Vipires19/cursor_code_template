# Cursor Code

Template reutilizável de engenharia de software assistida por IA. O agente principal orquestra e implementa. Skills e agents entram sob demanda.

Este repositório está preparado para uso local como ponto de partida. A licença própria permanece pendente. A distribuição pública ainda depende dessa decisão e das pendências registradas em `THIRD_PARTY_NOTICES.md`.

## O que este template contém

- `AGENTS.md`: política always-on, curta.
- `.agents/skills/`: 17 skills instaladas.
- `.cursor/agents/`: 4 agents sob demanda.
- `templates/`: tarefa, handoff, delegação, quality gate, ADR, threat model e instruções do consumidor.
- `CATALOGO.md`: referência para elaborar prompts.
- `THIRD_PARTY_NOTICES.md`: origem e obrigações de terceiros.
- `scripts/validate_structure.py` e `tests/`: validação estrutural.
- `mcp.example.json` e `.env.example`: exemplos sem segredo.

O harness é agnóstico de tecnologia. Não instala dependência, scanner nem MCP.

## Iniciar um projeto novo

1. Copie este repositório para o diretório do projeto novo, ou use-o como template local.
2. Crie um repositório Git próprio no destino, se ainda não existir.
3. Leia `AGENTS.md` e `CATALOGO.md`.
4. Preencha a seção **Projeto** de `AGENTS.md` com stack, restrições, comandos de teste e o que o agente não deve fazer.
5. Se o destino já tiver instruções locais, mescle com `templates/agents-consumidor.md`: a política do framework fica no bloco **Cursor Code**; as instruções locais ficam em **Projeto**.
6. Não copie `docs/trabalho/TAREFA_ATUAL.md` de outro projeto. Crie a tarefa só quando o trabalho for moderado, complexo ou de risco.
7. Não trate `docs/AUDITORIA_*`, `docs/validacao/` nem o roadmap suspenso como contexto obrigatório.

## Configurar o contexto do projeto

Registre stack, restrições, comandos de teste e o que o agente não deve fazer na seção **Projeto** de `AGENTS.md`. Preserve regras locais. Não apague essa seção ao atualizar o framework.

`docs/trabalho/` e `docs/handoffs/` começam vazios, salvo `.gitkeep`. Handoff é manual, via `session-handoff`.

## Usar skills e agents

- Skill: cite o nome no prompt, por exemplo `use api-patterns`. A `description` pode candidatar o uso; isso não garante seletividade.
- `session-handoff`: somente pelo menu `/` ou pedido explícito.
- Agent: peça a delegação pelo nome, com escopo, arquivos e proibição de alteração quando for revisão.
- Tarefa simples não delega e não carrega o catálogo inteiro.
- O agente principal implementa, executa a suíte do projeto e confere o diff depois de delegação relevante.

Detalhes: `CATALOGO.md`.

## Configurar MCPs sem versionar credenciais

1. Copie `mcp.example.json` para o arquivo local da IDE, em geral `.cursor/mcp.json`.
2. Preencha comando, argumentos e variáveis no ambiente local.
3. Use `.env.example` só como modelo. O `.env` preenchido não entra no Git.
4. Não versione `mcp.json`, `.env` nem chave.

O `.gitignore` já ignora esses arquivos.

## Incorporar em um projeto existente

1. Copie `.agents/skills/`, `.cursor/agents/`, `templates/`, `CATALOGO.md` e `THIRD_PARTY_NOTICES.md`.
2. Se o consumidor ainda não tiver `AGENTS.md`, copie o do template e preencha **Projeto**.
3. Se o consumidor já tiver `AGENTS.md`, mescle com `templates/agents-consumidor.md`. Cole a política do framework em **Cursor Code** e mantenha as instruções particulares em **Projeto**. Não sobrescreva **Projeto**.
4. Não substitua rules, docs, tarefa atual, MCP local nem `.gitignore` do consumidor sem revisão.
5. Rode `python3 scripts/validate_structure.py` só se o destino for este template. Em projeto consumidor, a validação estrutural do harness é opcional.

## Atualizar componentes depois

1. Compare o componente instalado com a origem e o commit registrados em `CATALOGO.md`.
2. Reaplique só as adaptações listadas no catálogo.
3. Atualize `THIRD_PARTY_NOTICES.md` se a origem ou a licença mudar.
4. Rode o validador e os testes deste repositório.
5. Não atualize o lote inteiro sem revisar diff e licença.

## Validação local

```bash
python3 scripts/validate_structure.py
python3 -m unittest tests.test_validate_structure -v
```

A descoberta pela IDE depende de sessão nova. O validador não comprova acionamento nem isolamento.

## Licença

Nenhum `LICENSE` próprio foi criado. MIT é candidata, não decisão publicada. Componentes de terceiros conservam as licenças e os avisos em `THIRD_PARTY_NOTICES.md`.

## Histórico

O roadmap autoral de reescrita individual foi suspenso. Relatórios e auditorias anteriores permanecem em `docs/` para rastreabilidade. Checkpoint da Fase 3: `6e1e4d049c21fc511175ff8cca66e7f23e2f45f8`.
