---
name: database-design
description: Modela persistência, integridade, índices de desenho e migrations. Use quando a tarefa criar ou alterar tabela, coluna, relacionamento, constraint, índice de desenho, retenção ou migration. Não use em typo, CSS, API sem persistência nova ou tuning de consulta já modelada. Não assume PostgreSQL, SQLAlchemy nem Alembic.
metadata:
  origin-repo: claude-code-templates
  origin-commit: "51690ba21b6836720b2943f916703c399cfc338e"
  origin-paths: "cli-tool/components/skills/development/database-design/"
  origin-license: MIT
  reuse-class: ADAPTAR
  cursor-code-license: pending
  adaptation: "Sem scripts/schema_validator.py; sem allowed-tools Claude; optimization.md nao entra; seguir o banco e o ORM do projeto; sem default PostgreSQL."
---

# Database design

Desenha persistência e integridade. Independente de banco e de ORM. Não substitui `performance-engineering` nem `secure-coding`. Não acessa banco de produção para validação.

## Quando aplicar

- Tabela, coluna, relacionamento, constraint ou índice de desenho.
- Migration, retenção ou mudança de schema com dado existente.
- Escolha de banco ou de estratégia de persistência, quando a tarefa pedir.

## Quando não aplicar

- Typo, CSS ou ajuste sem persistência.
- API sem modelo novo.
- Otimização de consulta já modelada: isso é `performance-engineering`, com evidência.
- Tuning com `EXPLAIN` como primeira ação.

## Entradas

- Requisito de persistência.
- Schema, migrations e ORM ou SQL já existentes no projeto.
- Documentação da tecnologia em uso, quando o detalhe do banco importar. Consulte a documentação da ferramenta; não assuma vendor.
- `docs/trabalho/TAREFA_ATUAL.md`, se houver tarefa acompanhada.

## Procedimento

1. Leia o schema e o fluxo de migration do projeto. Siga o banco e o ORM existentes. Não defaultar PostgreSQL, SQLAlchemy nem Alembic.
2. Modele no nível pedido: conceitual, lógico ou físico. Entidades, relacionamentos, chaves e constraints.
3. Normalize quando houver repetição, atualização múltipla ou relacionamento claro. Desnormalize só com justificativa de leitura, dado estável ou busca conjunta.
4. Garanta integridade referencial e regras de exclusão explícitas. Aponte dado pessoal e tenant quando o schema os tiver.
5. Crie índice só para consulta demonstrada: filtro, junção, ordenação ou unicidade. Não indexe de forma indiscriminada.
6. Trate transação, concorrência e consistência no recorte da mudança, inclusive gravações que continuam durante a migration.
7. Planeje migration compatível com dado existente e com a versão da aplicação ainda em execução. Prefira expand/contract. Proteja novas gravações antes e durante o backfill. Valide os dados antes de impor constraint ao conjunto. Não imponha sequência universal: fornecedor, volume, locks, disponibilidade e deploy mudam a ordem segura. Tenha rollback ou recuperação. Identifique risco de perda de dados, inclusive em restauração.
8. Não execute migration destrutiva sem autorização humana explícita. Não acesse produção para validar.
9. Não proponha Redis ou cache sem necessidade demonstrada.
10. Leia só a referência pedida pelo tema:
    - schema: `references/schema.md`
    - índice de desenho: `references/indexing.md`
    - migration ou dado existente: `references/migrations.md`
11. Se a escolha de banco for decisão estrutural, aponte `architecture` pelo nome. Não a carregue automaticamente.

## Saídas

Proposta de modelo, constraints, índices justificados, impacto de migration, riscos de perda de dados e o que não fazer agora.

## Limites

- Não impor vendor, ORM ou ferramenta de migration.
- Não criar índice sem consulta.
- Não misturar modelagem com tuning.
- Não carregar outras skills automaticamente.
- Description não garante seletividade. Se esta skill for acionada fora de escopo, ignore o procedimento e siga a tarefa.

## Falhas

- Banco ou ORM do projeto desconhecidos: leia o repositório; se ainda faltar, pergunte só essa preferência.
- Migration destrutiva sem autorização: pare.
- Pedido de acesso a produção: recuse; use schema, migration e ambiente autorizado.

## Origem

Classe ADAPTAR.

- Licença dos componentes externos: MIT geral do repositório de origem, Copyright (c) 2025 Daniel (San) Ávila. A pasta não tem `LICENSE` próprio.
- Obrigações de atribuição: preservar o aviso MIT e o copyright do material reaproveitado, conforme `THIRD_PARTY_NOTICES.md`.
- Conteúdo reaproveitado: leitura seletiva; recusa de default PostgreSQL; schema, índice de desenho e migration expand/contract.
- Contribuição autoral do Cursor Code: independência de SQLAlchemy/Alembic, impacto de dado pessoal e tenant, recusa de produção e de migration destrutiva sem autorização.
- Licença própria do Cursor Code: pendente. Este arquivo não declara MIT para a contribuição autoral.
