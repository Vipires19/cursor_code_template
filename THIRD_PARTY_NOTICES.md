# Avisos de terceiros

Este arquivo registra origem e obrigações de componentes do Cursor Code.

A ausência de `LICENSE` individual ou de campo `license` no frontmatter **não** demonstra, isoladamente, ausência de licença aplicável. Antes de copiar ou adaptar texto externo, verificar licença geral do repositório de origem, origem do trecho e obrigações pertinentes.

A licença própria deste repositório permanece pendente. Este arquivo não concede licença.

## Classificação

| Classe | Significado |
|---|---|
| Autoral | Texto original do Cursor Code |
| Adotado | Componente externo incorporado com alteração mínima |
| Adaptado | Componente externo reescrito para o layout e os contratos da V1 |
| Consolidado | Combinação de fontes, com texto original de integração |

## Fase 1 — Fundação

Nenhum componente externo foi incorporado nesta fase.

| Componente | Classe | Origem | Licença | Observação |
|---|---|---|---|---|
| `AGENTS.md` | Autoral | Cursor Code | pendente | Política always-on original |
| templates | Autoral | Cursor Code | pendente | Contratos originais |
| `scripts/validate_structure.py` | Autoral | Cursor Code | pendente | Validador estrutural original |
| `tests/` | Autoral | Cursor Code | pendente | Testes da fundação |

## Componentes previstos, ainda não incorporados

As 17 skills e os 4 subagents da V1 ainda não existem neste repositório. Quando forem implementados, cada um entra nesta tabela com classe, origem, commit, caminhos e obrigações.

Pendências que bloqueiam cópia literal, até nova verificação:

- `owasp-security` sem `LICENSE` na pasta;
- `k6-load-testing` sem `license`;
- `observability-engineer` sem `license` no frontmatter;
- Apache-2.0 de `frontend-design` sem copyright preenchido;
- texto CC-BY de `ui-ux-designer` não entra;
- Superpowers: preservar MIT e crédito de Jesse Vincent se houver trecho.
