# Schema

Leia este arquivo somente quando a tarefa pedir modelagem de entidades, chaves ou relacionamentos.

## Normalização

Normalize quando o dado se repetir, a atualização exigir várias escritas, o relacionamento for claro ou a consulta se beneficiar de tabelas separadas.

Desnormalize somente com justificativa: leitura crítica, dado que raramente muda, busca sempre conjunta ou consulta que precisa ser mais simples. Registre o custo de consistência.

## Chaves

Escolha a chave pelo contexto do projeto, não por moda:

- sequencial: aplicação simples, um banco;
- UUID ou ULID: distribuição, exposição externa ou ordenação temporal;
- chave natural: só quando o significado de negócio for estável.

## Relacionamentos

- um-para-um: extensão, tabela própria com FK;
- um-para-muitos: FK no lado filho;
- muitos-para-muitos: tabela de junção.

Defina `ON DELETE` de forma explícita: CASCADE, SET NULL, RESTRICT ou SET DEFAULT, conforme o risco de órfão ou de perda.

## Tempo e exclusão

Quando o domínio pedir auditoria, registre criação e atualização. Soft delete só se a retenção exigir. Prefira timestamp com fuso quando o banco o suportar.

Não copie tipos de um vendor se o projeto usar outro banco.
