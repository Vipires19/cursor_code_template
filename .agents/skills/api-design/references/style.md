# Estilo de API

Leia este arquivo somente quando a tarefa precisar escolher ou confirmar o paradigma do contrato.

Pergunte quem consome a API, se o contrato é público, se o cache HTTP importa e qual estilo o projeto já usa.

| Estilo | Cabe quando | Custo típico |
|---|---|---|
| REST/HTTP | API pública ou vários clientes | over/under-fetching possível |
| GraphQL | vários clientes com recortes diferentes de um grafo | cache e complexidade de consulta |
| RPC tipado | cliente e servidor no mesmo ecossistema de tipos | acoplamento de stack |
| Evento/webhook | notificação assíncrona | entrega, retry, idempotência |
| gRPC | serviço interno com necessidade de desempenho | menos amigável a cliente público |

Não defaultar REST. Não criar skill ou playbook por estilo. Se o projeto já tem um estilo, preserve-o salvo justificativa concreta.
