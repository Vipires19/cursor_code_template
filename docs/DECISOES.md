# Decisões

Registro das decisões vigentes do Cursor Code. Não replica a arquitetura.

| Decisão | Estado |
|---|---|
| Proposta atual | template reutilizável com skills e agents selecionados |
| Inventário | 18 skills e 4 agents |
| Execução | agente principal implementa, testa e confere o diff |
| Skills | sob demanda; `description` não garante seletividade |
| Subagents | condicionais; isolamento técnico não comprovado |
| Fallback de revisão | agente principal com a skill pertinente |
| Continuidade | `docs/trabalho/TAREFA_ATUAL.md`; handoff manual |
| Quality gate | política comportamental; evidência observável |
| P0 e P1 | bloqueiam a entrega |
| Frontmatter e tools | não são fronteira de segurança |
| Aprovação humana | não substitui controles técnicos |
| Distribuição | cópia manual; sem instalador |
| Licença própria | pendente; MIT é candidata; sem `LICENSE` próprio |
| `observability-engineer` | não instalado; licença não confirmada |
| Push e publicação | não autorizados neste ciclo |
| Histórico Git | preserva auditorias, experimentos e roadmaps removidos da árvore atual |

## Pendências

- Decisão final da licença própria.
- Isolamento técnico de subagents.
- Publicação do repositório.
- Validação comportamental em sessão nova da IDE, quando a mudança depender disso.
