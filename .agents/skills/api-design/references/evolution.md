# Evolução e versionamento

Leia este arquivo somente quando a mudança puder afetar consumidor existente ou pedir versão.

## Compatibilidade

Prefira mudança aditiva: campo opcional, endpoint novo, código de erro novo documentado. Remover campo, mudar tipo, mudar semântica ou tornar campo obrigatório é quebra.

Liste consumidores conhecidos e o impacto. Contrato público quebrado pede aprovação humana.

## Quando versionar

Versione quando o contrato for público, a quebra for inevitável ou houver consumidor externo que não possa migrar no mesmo passo.

| Estratégia | Uso |
|---|---|
| URI | `/v1/...`, descoberta simples |
| Header | URL estável, descoberta mais difícil |
| Query | fácil de acrescentar, contrato mais confuso |
| Sem versão | API interna evoluída com cuidado; arriscado em API pública |

GraphQL costuma evoluir o schema sem versão de URI. RPC tipado depende da compatibilidade dos tipos. Não invente versão se a mudança for aditiva e interna.

Mantenha versão antiga só enquanto houver consumidor. Documente depreciação.
