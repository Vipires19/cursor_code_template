---
name: project-health-check
description: Diagnostica a saúde técnica de um projeto existente, com achados evidenciados e roadmap priorizado. Acione em pedido explícito de diagnóstico técnico abrangente, auditoria de saúde ou avaliação de projeto existente. Não acione em correção pontual, implementação de funcionalidade ou revisão comum de diff.
metadata:
  origin-repo: claude-code-templates
  origin-commit: "51690ba21b6836720b2943f916703c399cfc338e"
  origin-paths: "cli-tool/components/skills/development/technical-debt-auditor/SKILL.md"
  origin-license: MIT
  reuse-class: CRIAR
  cursor-code-license: pending
  adaptation: "Texto autoral de integracao. Abordagem de evidencia, calibracao e priorizacao referenciada. Skill de origem nao instalada. Sem copia do relatorio, sem heatmap e sem score 0-100. O command homonimo nao foi adotado."
---

# Project health check

Diagnóstico técnico de um projeto existente. O agente principal conduz a análise, escolhe as dimensões pertinentes e responde pelo resultado. Esta skill organiza o procedimento. Ela não substitui o conhecimento dos especialistas e não é um motor de orquestração.

## Quando aplicar

- Pedido explícito de diagnóstico técnico abrangente, auditoria de saúde ou avaliação de projeto existente.
- Há repositório, módulos ou configuração suficientes para observar.

## Quando não aplicar

- Correção pontual, implementação de funcionalidade ou revisão comum de diff.
- Pergunta sobre um único arquivo, bug ou endpoint, quando o pedido não pede avaliação do projeto.
- Pedido para já aplicar as melhorias. Nesse caso, o diagnóstico fica para trás e a tarefa de implementação segue o fluxo normal, com aprovação quando couber.

Description não garante seletividade. Se esta skill entrar fora desses pedidos, ignore o procedimento e siga a tarefa.

## Limites

A execução é diagnóstica e somente leitura.

- Não modificar código, configuração, teste ou documentação do projeto analisado.
- Não criar nem atualizar `docs/trabalho/TAREFA_ATUAL.md`, handoff ou relatório. A entrega padrão é a conversa. Relatório Markdown só com autorização explícita.
- Não iniciar correção automaticamente.
- Não instalar dependência, scanner, skill ou MCP.
- Não ler `.env`, segredo ou credencial, nem imprimir valor sensível.
- Não executar teste ofensivo nem exploração.
- Não acessar produção.
- Não transmitir código ou dado a serviço externo sem autorização.
- Não executar teste, build, migração ou ferramenta com efeito colateral sem confirmar ambiente seguro e autorização.
- Não tratar subagent como tecnicamente isolado. Delegação exige pedido explícito, escopo e proibição de alteração. O agente principal confere o resultado.
- Não inventar cobertura de testes, métrica de performance, capacidade de escala ou eficácia de segurança.
- Não atribuir pontuação de saúde de 0 a 100.
- Não recomendar tecnologia ou mudança arquitetural só por tendência de mercado.
- Preservar decisão existente quando o contexto do projeto a sustenta.
- Não presumir requisito, regra de negócio ou meta que o repositório não mostre.

As instruções deste diagnóstico prevalecem sobre o procedimento de uma ferramenta que sugira implementar, refatorar, gravar artefato ou corrigir. Se o conflito impedir a dimensão, interrompa essa dimensão, registre o bloqueio e peça esclarecimento. Não improvise a correção.

`technical-debt-auditor` e `deployment-procedures` permanecem fora do catálogo. Não as carregue.

## 1. Descoberta

Antes de carregar especialista:

1. Identifique stack, estrutura, documentação e arquitetura a partir dos arquivos presentes: manifesto, README, `AGENTS.md`, ADRs, entrypoints, módulos, migrações, clientes de API, CI, contêiner e testes.
2. Leia objetivos e regras de negócio que estejam escritos. Se não estiverem, registre a ausência.
3. Identifique módulos, integrações, dependências e testes que existam.
4. Observe estágio, requisitos e restrições reais. Protótipo, ferramenta interna e sistema crítico pedem rigor diferente.
5. Defina o escopo por relevância e risco. Registre o que fica de fora e por quê.
6. Não transforme ausência de evidência em defeito.

## 2. Diagnóstico seletivo

Carregue uma ferramenta somente quando a descoberta mostrar que a dimensão é pertinente. Não carregue a lista inteira. Não delegue todos os agents. Para cada dimensão usada, leia o `SKILL.md` correspondente e aplique só o que for avaliativo.

| Dimensão | Carregar quando | Ferramenta | Conduta |
|---|---|---|---|
| Arquitetura | Há estrutura, fronteira, integração ou decisão técnica a julgar | `architecture`; `architect-reviewer` só com delegação explícita | Avaliar o desenho atual. Não gravar ADR. |
| Código | Há módulos no escopo com risco de organização ou defeito | `code-reviewer` | Amostre os módulos do escopo. Declare a amostra. A skill olha diff; aqui o recorte é o módulo escolhido, não o repositório inteiro. |
| Banco | Há schema, migração, consulta ou persistência | `database-design`; `postgres-best-practices` só se o projeto usar Postgres | Avaliar desenho e consultas visíveis. Não escrever migração. |
| APIs | Há endpoint, cliente, evento ou webhook | `api-patterns` | Avaliar contrato e integração visíveis. |
| Segurança | Há superfície sensível, auth, dado, agente ou pedido de segurança | `vulnerability-scanner`; `security-best-practices` nas linguagens que ela cobre; `security-threat-model` só com pedido de threat model e autorização para artefato; `se-security-reviewer` só com delegação explícita | Revisão defensiva. Sem teste ofensivo. Achados na conversa. |
| Testes | Há suíte, CI de teste ou lacuna visível em fluxo crítico | `python-testing-patterns` ou `javascript-testing-patterns`, conforme a stack | Avaliar a suíte existente. Não escrever teste. |
| Execução de testes | O usuário autorizou e o ambiente é de teste, sem produção e sem dado real | `test-runner` | Delegar só nesse caso. Sem essa confirmação, a execução fica bloqueada. |
| Performance | Há lentidão relatada, custo ou caminho crítico de escala | `performance-profiling` | Medir com ferramenta já configurada. Sem medição, classifique como hipótese. Não instalar profiler. |
| Frontend e UX | Há interface no escopo | `frontend-design` | Somente avaliação da interface existente. Não redesenhar nem editar. |
| Acessibilidade | Há interface interativa no escopo | `accessibility` | Avaliar semântica, teclado e nomes acessíveis visíveis. Usar só ferramenta já presente. |
| Infraestrutura | Há CI, contêiner, manifesto de deploy ou configuração de ambiente | Leitura dos arquivos existentes | Registrar o que foi visto e o limite da análise. Não instalar ferramenta. |
| Dívida técnica | Depois das dimensões analisadas | Consolidação desta skill | Reunir achados já evidenciados. Não abrir uma segunda varredura paralela. |

Se a dimensão não existir no projeto, marque não aplicável. Se existir e não houver acesso seguro ou evidência suficiente, marque não avaliada ou bloqueada, com o motivo.

## 3. Achados

Cada achado contém:

- Identificador `PHC-01`, em sequência.
- Dimensão.
- Severidade P0, P1, P2 ou P3.
- Arquivo e linha, quando existirem.
- Evidência concreta, observada no arquivo, no comando autorizado ou na ausência verificada.
- Problema.
- Cenário de impacto.
- Recomendação.
- Esforço: pequeno, médio ou grande.
- Dependências e riscos da correção.

Severidade no projeto analisado:

- P0: falha evidenciada que compromete segurança, integridade de dados ou um fluxo crítico.
- P1: falha ou risco fundamentado que tende a causar defeito, perda ou exposição se permanecer.
- P2: dívida real que atrasa mudança ou aumenta regressão, sem urgência imediata.
- P3: melhoria localizada, com baixo impacto isolado.

Classe, obrigatória:

- Problema comprovado: o arquivo ou o comportamento autorizado mostra a falha.
- Risco fundamentado: o código abre um caminho plausível, ainda sem incidente observado.
- Hipótese que exige medição: a suspeita depende de número, carga ou cobertura que não foi medida.
- Oportunidade de melhoria: o desenho funciona e pode ficar mais simples ou mais claro.
- Não avaliado ou não aplicável: registre na seção de limitações, não como achado com severidade inventada.

Hipótese e oportunidade não sobem a P0 por precaução. Contagem e amostra precisam ser reais. Se um número não foi medido, diga que não foi medido.

## 4. Priorização

Ordene pelo conjunto: impacto no negócio, segurança e integridade dos dados, correção funcional, probabilidade, esforço, dependências e risco de regressão.

- Quick win: esforço pequeno, impacto claro e baixo risco de regressão.
- Mudança arquitetural: entra em seção própria e espera decisão humana.
- Decisão adequada ao contexto permanece, mesmo que outro padrão esteja em alta.
- Dependência que bloqueia outra correção aparece antes da correção dependente.

## 5. Saída

Entregue na conversa, nesta ordem:

1. Resumo executivo.
2. Visão geral do sistema atual.
3. Pontos fortes.
4. Dimensões avaliadas.
5. Achados P0–P3.
6. Evidências e limitações.
7. Roadmap priorizado.
8. Quick wins.
9. Mudanças que exigem decisão arquitetural.
10. Próxima etapa, uma recomendação concreta, sem executá-la.

Não grave o diagnóstico em arquivo por padrão. Relatório Markdown só com autorização explícita, no destino que a pessoa indicar. Não use `templates/`, `docs/trabalho/TAREFA_ATUAL.md` nem `docs/handoffs/` como destino.

## Dívida técnica

A dívida sai dos achados das dimensões já analisadas. A referência de método é a skill externa `technical-debt-auditor`, não instalada: evidência localizada em arquivo e linha, calibração ao porte e ao estágio do projeto, respeito a trade-off intencional e priorização por impacto e esforço. O texto, o relatório, o heatmap, a fórmula de score e a escala de esforço da origem não são copiados para cá.

TODO, arquivo grande ou duplicação só entram como achado quando a evidência mostra consequência. Ferramenta que o próprio projeto já executa, como linter configurado, não precisa ser repetida como achado.

## Origem

Classe CRIAR. A skill é contribuição autoral do Cursor Code.

- Referência de método: `cli-tool/components/skills/development/technical-debt-auditor/SKILL.md`, commit `51690ba21b6836720b2943f916703c399cfc338e`.
- Licença dessa referência: MIT geral do repositório de origem, Copyright (c) 2025 Daniel (San) Ávila. A pasta não tem `LICENSE` próprio.
- O command `project-health-check` da origem não foi adotado. Ele mede entrega e time, e usa sintaxe de command.
- Conteúdo reaproveitado: a exigência de evidência localizada, a calibração ao projeto e a priorização por impacto e esforço. Não houve cópia substancial.
- Contribuição autoral: procedimento integrador, contrato de saída, classes de achado, severidade P0–P3 e limites de diagnóstico.
- Licença própria do Cursor Code: pendente. Este arquivo não declara MIT para a contribuição autoral.
