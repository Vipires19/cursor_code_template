# Cursor Code

Template reutilizável de engenharia de software assistida por IA. O agente principal orquestra e implementa. Skills e agents entram sob demanda.

Este repositório está preparado para uso local como ponto de partida. A licença própria permanece pendente. A distribuição pública ainda depende dessa decisão e das pendências registradas em `THIRD_PARTY_NOTICES.md`.

## O que é o Cursor Code

Harness em Markdown versionável, agnóstico de tecnologia. Não instala dependência, scanner nem MCP.

- `AGENTS.md`: política always-on, curta.
- `.agents/skills/`: 18 skills instaladas.
- `.cursor/agents/`: 4 agents sob demanda.
- `templates/`: tarefa, handoff, delegação, quality gate, ADR, threat model e instruções do consumidor.
- `CATALOGO.md`: inventário, acionamento, origem, adaptações e limitações.
- `docs/ARQUITETURA.md`: arquitetura implementada.
- `docs/DECISOES.md`: decisões vigentes.
- `THIRD_PARTY_NOTICES.md`: origem e obrigações de terceiros.
- `scripts/validate_structure.py` e `tests/`: validação estrutural.
- `mcp.example.json` e `.env.example`: exemplos sem segredo.

## Como utilizar em projetos novos

1. Copie este repositório para o diretório do projeto novo, ou use-o como template local.
2. Crie um repositório Git próprio no destino, se ainda não existir.
3. Leia `AGENTS.md` e `CATALOGO.md`.
4. Preencha a seção **Projeto** de `AGENTS.md` com stack, restrições, comandos de teste e o que o agente não deve fazer.
5. Se o destino já tiver instruções locais, mescle com `templates/agents-consumidor.md`: a política do framework fica no bloco **Cursor Code**; as instruções locais ficam em **Projeto**.
6. Não copie `docs/trabalho/TAREFA_ATUAL.md` de outro projeto. Crie a tarefa só quando o trabalho for moderado, complexo ou de risco.

`docs/trabalho/` e `docs/handoffs/` começam vazios, salvo `.gitkeep`. Handoff é manual, via `session-handoff`.

## Como incorporar em projetos existentes

1. Copie `.agents/skills/`, `.cursor/agents/`, `templates/`, `CATALOGO.md` e `THIRD_PARTY_NOTICES.md`.
2. Se o consumidor ainda não tiver `AGENTS.md`, copie o do template e preencha **Projeto**.
3. Se o consumidor já tiver `AGENTS.md`, mescle com `templates/agents-consumidor.md`. Cole a política do framework em **Cursor Code** e mantenha as instruções particulares em **Projeto**. Não sobrescreva **Projeto**.
4. Não substitua rules, docs, tarefa atual, MCP local nem `.gitignore` do consumidor sem revisão.
5. Rode `python3 scripts/validate_structure.py` só se o destino for este template. Em projeto consumidor, a validação estrutural do harness é opcional.

## Como utilizar skills e agents

- Skill: cite o nome no prompt, por exemplo `use api-patterns`. A `description` pode candidatar o uso; isso não garante seletividade.
- `project-health-check`: diagnóstico de projeto existente, somente com pedido explícito. Não altera a aplicação.
- `session-handoff`: somente pelo menu `/` ou pedido explícito.
- Agent: peça a delegação pelo nome, com escopo, arquivos e proibição de alteração quando for revisão.
- Tarefa simples não delega e não carrega o catálogo inteiro.
- O agente principal implementa, executa a suíte do projeto e confere o diff depois de delegação relevante.
- Subagents não possuem isolamento técnico comprovado. Frontmatter não é fronteira de segurança.

Detalhes: `CATALOGO.md`. Arquitetura: `docs/ARQUITETURA.md`.

## Como validar e atualizar o template

Validação local:

```bash
python3 scripts/validate_structure.py
python3 -m unittest tests.test_validate_structure -v
```

A descoberta pela IDE depende de sessão nova. O validador não comprova acionamento nem isolamento.

Para atualizar componentes:

1. Compare o componente instalado com a origem e o commit registrados em `CATALOGO.md`.
2. Reaplique só as adaptações listadas no catálogo.
3. Atualize `THIRD_PARTY_NOTICES.md` se a origem ou a licença mudar.
4. Rode o validador e os testes deste repositório.
5. Não atualize o lote inteiro sem revisar diff e licença.

## MCPs sem versionar credenciais

1. Copie `mcp.example.json` para o arquivo local da IDE, em geral `.cursor/mcp.json`.
2. Preencha comando, argumentos e variáveis no ambiente local.
3. Use `.env.example` só como modelo. O `.env` preenchido não entra no Git.
4. Não versione `mcp.json`, `.env` nem chave.

O `.gitignore` já ignora esses arquivos.

## Licença

Nenhum `LICENSE` próprio foi criado. MIT é candidata, não decisão publicada. Componentes de terceiros conservam as licenças e os avisos em `THIRD_PARTY_NOTICES.md`.
