# Contratos, erros e paginação

Leia este arquivo somente quando a tarefa definir schema, erro ou coleção.

## Resposta

Escolha um formato e mantenha-o: dado direto, envelope ou o padrão já usado no projeto. Não misture formatos no mesmo contrato sem motivo.

## Erro

Inclua código estável para o cliente, mensagem segura e, quando útil, erros por campo e identificador de pedido. Não devolva stack, SQL, caminho interno nem segredo.

## Validação

Declare campos obrigatórios, tipos, limites e o que acontece com campo desconhecido. Rejeite dado inválido no contrato; não confie só no cliente.

Derive a regra do requisito e do contrato. Prefira biblioteca ou validador já confiável do projeto, ou o padrão público do formato quando ele existir. Não invente restrição mais estrita, nem regra própria de formato, sem justificativa registrada.

## Paginação, filtro e ordenação

| Tipo | Cabe quando | Limite |
|---|---|---|
| Offset | coleção pequena, salto de página | degrada em coleção grande |
| Cursor | coleção grande, avanço sequencial | não salta página com facilidade |
| Keyset | desempenho e chave ordenável | exige chave estável |

Filtro e ordenação entram no contrato com campos permitidos. Não exponha ordenação arbitrária por coluna interna.

## Idempotência

Criação ou ação retentável declara chave de idempotência ou outro mecanismo quando o cliente puder repetir o pedido.

Separe três coisas: se a repetição é segura; se o estado final fica equivalente; se há efeito colateral a cada tentativa. Coincidir o estado final não autoriza afirmar idempotência quando a repetição dispara efeito novo.
