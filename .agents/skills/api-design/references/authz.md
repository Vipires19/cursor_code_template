# Autenticação e autorização no contrato

Leia este arquivo somente quando a superfície exigir identidade ou permissão. Isto é critério de desenho, não auditoria nem teste ofensivo.

## Distinção

- Autenticação: quem faz a chamada.
- Autorização: o que essa identidade pode ler ou alterar.

Um contrato pode exigir as duas. Falha de autenticação e falha de autorização não compartilham o mesmo significado nem, em HTTP, o mesmo código.

## O que o contrato declara

- se a operação é pública ou autenticada;
- qual esquema o projeto já usa (sessão, token, chave de API, OAuth), sem impor um padrão novo;
- quais papéis ou escopos autorizam a operação;
- se o recurso pertence a outro titular, tenant ou organização.

## Riscos de desenho, sem exploração

No desenho, verifique se o contrato:

- impede acesso a recurso de outro titular só por conhecer o identificador;
- não aceita campo de privilégio enviado pelo cliente;
- não expõe operação administrativa na mesma superfície pública sem autorização;
- não devolve dado além do necessário;
- trata webhook e callback com autenticidade da origem.

Não reproduza procedimento de ataque, payload, bypass ou replay. Implementação segura aponta `secure-coding`. Revisão defensiva aponta `security-review`, quando essa skill existir. Não as carregue automaticamente nesta fase.
