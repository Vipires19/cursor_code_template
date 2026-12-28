# Semântica HTTP

Leia este arquivo somente quando o contrato for HTTP/REST.

## Recursos

Use substantivos, não verbos. Prefira plural e o padrão de nome já usado no projeto. Aninhe relacionamento só enquanto a URL continuar rasa.

## Métodos

| Método | Uso | Seguro | Idempotente |
|---|---|---|---|
| GET | leitura | sim | sim |
| POST | criação ou ação não idempotente | não | não |
| PUT | substituição | não | sim |
| PATCH | atualização parcial | não | em geral não |
| DELETE | remoção | não | sim |

Idempotente descreve o estado final após repetir o mesmo pedido. Não significa ausência de efeito colateral: log, cobrança, e-mail ou evento podem duplicar mesmo quando o recurso termina igual. `POST` e `PATCH` só se declaram idempotentes com mecanismo explícito, por exemplo chave de idempotência. Não classifique uma operação como idempotente só porque uma repetição parece inofensiva.

## Códigos

| Situação | Código |
|---|---|
| leitura ok | 200 |
| criado | 201 |
| sucesso sem corpo | 204 |
| pedido malformado | 400 |
| autenticado de forma inválida ou ausente | 401 |
| autenticado, sem permissão | 403 |
| recurso inexistente | 404 |
| conflito de estado | 409 |
| `Content-Type` ou `Content-Encoding` não suportado | 415 |
| sintaxe válida, dado inválido | 422 |
| limite de taxa | 429 |
| falha do servidor | 500 |

401 não é 403. Não use 200 para erro de negócio. `Content-Type` não suportado é 415, não 400. 400 cabe quando o pedido está malformado, inclusive tipo ausente ou incoerente com o corpo, se o contrato HTTP do projeto assim distinguir.
