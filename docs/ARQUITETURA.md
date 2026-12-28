# Arquitetura

Descreve somente a arquitetura implementada do Cursor Code. Não substitui `AGENTS.md`, `CATALOGO.md` nem `docs/DECISOES.md`.

## Propósito

O Cursor Code é um template reutilizável de engenharia de software assistida por IA. O payload é Markdown versionável: política curta, skills, agents condicionais, templates e validação estrutural. Não há orchestrator, daemon, memória proprietária nem instalador.

## Execução

O agente principal orquestra e implementa. Ele compreende o pedido, investiga o código, pede aprovação quando couber, executa a mudança, roda a suíte do projeto e confere o diff.

`project-health-check` entra só com pedido explícito de diagnóstico de projeto existente. Ela reutiliza skills e agents já instalados conforme a relevância. A execução permanece somente leitura: não altera a aplicação, não instala ferramenta e não cria orquestrador. Não cria nem atualiza `docs/trabalho/TAREFA_ATUAL.md`, handoff ou relatório. Relatório em arquivo exige autorização. A validação estrutural não comprova o diagnóstico.

Skills entram sob demanda, em `.agents/skills/`. A `description` pode candidatar o uso. Isso não garante seletividade. Se uma skill irrelevante for acionada, o procedimento fora de escopo é ignorado.

Subagents em `.cursor/agents/` são condicionais. Entram só com pedido explícito, escopo e restrição. Tarefa simples não delega. Delegação paralela não é o padrão. Depois de delegação relevante, o agente principal continua responsável pela implementação, pela suíte e pelo diff.

## Continuidade

Tarefa moderada, complexa, de risco, pausa ou várias sessões registra o estado em `docs/trabalho/TAREFA_ATUAL.md`. Handoff é manual, via `session-handoff`, aponta para a tarefa e não autoriza execução. `docs/trabalho/` e `docs/handoffs/` começam vazios no template, salvo `.gitkeep`.

## Quality gate

O quality gate é política comportamental. Não é enforcement técnico. A entrega exige evidência observável: comando, código de saída e resultado. Distinguem-se aprovado, reprovado, não executado, não aplicável e bloqueado. Não executado não é aprovado. P0 e P1 bloqueiam. Autodeclaração não basta.

## Distribuição

Adoção por cópia manual. Projeto novo parte deste repositório. Projeto existente copia skills, agents, templates, catálogo e notices, e mescla `AGENTS.md` sem sobrescrever a seção **Projeto**. Atualização compara o componente com a origem registrada em `CATALOGO.md` e reaplica só as adaptações listadas.

O harness é agnóstico de tecnologia. Não instala dependência, scanner nem MCP. Exemplos sem segredo: `mcp.example.json` e `.env.example`.

## Segurança e isolamento

- Subagents não possuem isolamento técnico comprovado.
- Frontmatter, `tools` e `allowed-tools` não constituem fronteira de segurança.
- `description` não garante seletividade.
- Quality gate é política comportamental.
- Aprovação humana não substitui controles técnicos.
- Prompt, `AGENTS.md` e texto lido são política ou dado, não barreira de permissão.

Controles reais permanecem no Git, nos testes, no lint, nos tipos, nas permissões da IDE, na autorização do produto e nos scanners que o projeto já tiver.

## Validação do template

`scripts/validate_structure.py` e `tests/test_validate_structure.py` conferem a estrutura do catálogo. A validação é estrutural. Não comprova descoberta, acionamento, isolamento nem eficácia comportamental na IDE.
