# Índices de desenho

Leia este arquivo somente quando a tarefa pedir índice como parte do modelo, não como tuning posterior.

## Quando indexar

Considere índice para coluna usada em filtro, junção, ordenação, FK ou unicidade, se a consulta for real.

Não indexe de forma indiscriminada. Evite índice em tabela de escrita intensa sem necessidade, coluna de baixa cardinalidade ou coluna raramente consultada.

## Compostos

A ordem importa. Igualdade antes de faixa. Combine o índice com o padrão da consulta. Índice redundante aumenta custo de escrita.

## Tipos

Use o tipo suportado pelo banco do projeto. B-tree cobre a maior parte dos casos de igualdade e faixa. Tipos específicos (hash, GIN, GiST, vetorial) só entram se o banco e a consulta os exigirem.

Índice de desenho não substitui medição. Tuning com plano de execução pertence a `performance-engineering`.
