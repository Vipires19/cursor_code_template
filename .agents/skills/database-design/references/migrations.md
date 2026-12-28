# Migrations

Leia este arquivo somente quando a tarefa alterar schema com dado existente ou pedir estratégia de migration.

## Expand/contract

Não faça mudança incompatível em um único passo quando houver dado, consumidor ou aplicação ainda gravando.

Não existe sequência universal. A ordem segura depende do fornecedor, do volume, dos locks, da disponibilidade exigida e da estratégia de deploy. Consulte a documentação do banco em uso.

Princípios, não receita fixa:

- a versão antiga da aplicação e o schema intermediário precisam coexistir enquanto o deploy não terminar;
- coluna nova exigida no destino não pode ficar só anulável, com backfill, e só depois receber constraint, se a aplicação antiga continuar inserindo: nessa janela entram nulos novos;
- proteja novas gravações antes e durante o backfill, com o mecanismo que o banco oferecer: default compatível, constraint que já vale para linha nova, escrita dupla ou publicação da aplicação antes da restrição final;
- preencha o legado e valide o conjunto antes de tratar a constraint como plenamente aplicada;
- coluna removida: parar de usar, publicar, depois remover;
- renomear: adicionar o novo, migrar, publicar, remover o antigo;
- índice: usar a forma não bloqueante do banco, quando existir.

Adicionar constraint e varrer a tabela inteira pode bloquear escrita. Quando o banco permitir, separe imposição para linhas novas e validação do legado. Não copie sintaxe de um fornecedor para outro.

## Compatibilidade

Avalie impacto sobre dados existentes, defaults, nulos, FKs e código ainda em execução. Declare o que a aplicação antiga pode gravar em cada etapa. Teste a migration em cópia ou ambiente autorizado, nunca em produção como atalho.

## Rollback e perda

Toda migration relevante declara como reverter ou recuperar. Mudança destrutiva — drop, truncate, rewrite irreversível — exige autorização humana explícita.

Restaurar snapshot ou backup devolve o estado daquele instante. Gravações legítimas posteriores se perdem, salvo replay, PITR ou outro mecanismo do fornecedor que as preserve. Avalie esse impacto antes de propor restauração. Prefira recuperação progressiva quando o dano for parcial: corrigir linhas, reaplicar backfill ou avançar o expand/contract. Recuperação destrutiva, inclusive restore que descarta escrita posterior, exige autorização humana explícita.

Rode em transação quando o banco e a operação permitirem. Se a operação não for transacional, declare o risco e o ponto de recuperação.

Siga a ferramenta de migration do projeto. Alembic, Prisma, Flyway ou SQL puro só entram se o repositório já os usar.
