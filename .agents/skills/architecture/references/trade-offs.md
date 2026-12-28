# Trade-offs e ADR

Leia este arquivo somente quando a decisão for significativa e o procedimento de `architecture` pedir o quadro de trade-off.

## Quadro mínimo

Para cada alternativa real:

| Campo | Conteúdo |
|---|---|
| Contexto | problema, restrições, o que já existe |
| Opções | benefícios, custos, complexidade, quando cada uma vale |
| Decisão | escolha específica |
| Trade-offs aceitos | o que se abre mão e por que isso é aceitável |
| Consequências | positivas, negativas, mitigação |
| Revisitar | gatilho para reabrir a decisão |

Não invente números. Não esconda custo.

## Quando gravar ADR

Grave ADR com `templates/adr.md` quando a decisão for difícil de reverter, escolher tecnologia estrutural, mudar fronteira, contrato público ou persistência relevante.

Não grave ADR para patch, manutenção, detalhe de implementação ou configuração rotineira.

Status úteis: proposto, aceito, substituído, rejeitado. ADR aceito não se reescreve para mudar a decisão; um novo registro substitui o anterior.

Destino: `docs/DECISOES.md` ou o ADR do projeto. Não crie `docs/architecture/` só para copiar o layout de origem.
