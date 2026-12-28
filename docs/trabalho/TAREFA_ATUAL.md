# Tarefa atual

Fonte de verdade do estado da tarefa. Atualize este arquivo; não crie um segundo tracker.

## Objetivo

Revisar pontualmente a Fase 3 após validação comportamental e corrigir somente lacunas reais nas skills de desenho.

## Escopo

### Dentro

- Investigar P1 de `database-design` sobre migration com aplicação em funcionamento.
- Investigar P2 de recuperação em `database-design`.
- Investigar P2 de `api-design` sobre HTTP 415, validação e idempotência.
- Uniformizar orientação de seletividade nas três skills novas, se necessário.
- Executar validador e suíte completa.

### Fora

- Repetir os quatro cenários comportamentais.
- Modificar o ambiente descartável.
- G3, Fase 4, push.
- Reescrever componentes completos.

## Restrições

- Não realizar G3.
- Não iniciar a Fase 4.
- Não declarar seletividade resolvida por texto.
- Distinguir lacuna da skill, orientação já existente, falha do agente e ajuste realizado.

## Autorizações

A revisão pontual foi pedida após comportamento operacional favorável dos quatro cenários. Recuperar este arquivo não amplia autorização. G3 continua não autorizado.

## Critérios de aceite

- Lacunas reais corrigidas de forma pontual.
- Sequência universal de migration não imposta.
- Validador e suíte executados com evidência.
- Ambiente descartável intacto.

## Plano

1. Ler skills e referências atuais.
2. Consultar Context7 nos pontos técnicos.
3. Corrigir somente lacunas reais.
4. Validar estrutura, suíte e diff.
5. Relatar achados, ajustes, evidências e limitações.

## Progresso

- Lacunas confirmadas e ajustes pontuais aplicados.
- Validador e suíte executados.
- Ambiente descartável não modificado.
- G3 não realizado. Fase 4 não iniciada.

## Evidências

- `python3 scripts/validate_structure.py` exit 0; `APROVADO`.
- `python3 -m unittest tests.test_validate_structure -v` exit 0; 15 testes ok.
- Hash de `migrations.md` no ambiente F3 permanece `61148a6e80bba203e3f3ea5ad7e2c20149c588ed45d7282bd5cf21294f291372`, igual à cópia original.
- Cenários comportamentais: não repetidos nesta sessão.

## Bloqueios

- Aceite humano da Fase 3 pendente.
- Efeito comportamental dos ajustes não revalidado nesta sessão.

## Próxima ação

Aguardar aceite humano. Não realizar G3. Não iniciar a Fase 4.
