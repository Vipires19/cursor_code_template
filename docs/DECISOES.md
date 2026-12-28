# Decisões

Registro persistente das decisões do Cursor Code. Não substitui a arquitetura nem o roadmap.

## 2026-12-24 — Encerramento da Fase 0 e autorização da Fase 1

Origem: autorização humana. A Fase 0.4.4 foi aprovada. A Fase 0 foi oficialmente encerrada.

| Decisão | Estado |
|---|---|
| Roadmap de implementação | aprovado |
| Inventário de 17 skills e 4 subagents | confirmado |
| Fallback dos subagents | agente principal com a skill pertinente |
| Bloqueio de entregas por P0 e P1 | confirmado |
| Experimento complementar C3 | adiado; não executar agora |
| Licença própria | adiada; MIT permanece candidata; não criar `LICENSE` |
| Checkpoint Git local G0 | autorizado e realizado |
| Fase 1 | autorizada e executada neste ciclo |
| Fase 2 | não autorizada |
| Push | não autorizado |
| Checkpoint G1 | somente após aceite humano da fundação |

Hash do G0: `de60dd526ec8aadf640748fa3d62de121156a179`.

## 2026-12-24 — Fundação da Fase 1

A fundação cria `AGENTS.md`, templates, validador estrutural, testes, versão `0.1.0` e o esqueleto de notices.

Nenhuma skill definitiva, nenhum subagent definitivo e nenhuma rule permanente foram criados.

O catálogo vazio é válido nesta fase. Componentes futuros não são tratados como já disponíveis.

`AGENTS.md` é política textual. Não é fronteira técnica de segurança.

A validação de carregamento do `AGENTS.md` em sessão nova depende de confirmação humana na IDE.

## 2026-12-24 — Aceite operacional da Fase 1 e autorização da Fase 2

Origem: autorização humana. O responsável humano aceitou operacionalmente a fundação e autorizou o encerramento da Fase 1, o checkpoint Git local G1 e a implementação integral da Fase 2.

Limitações registradas no aceite:

- As validações automatizadas da fundação passaram, com seis testes aprovados.
- A validação operacional na IDE apresentou comportamento coerente com o `AGENTS.md`: typo classificado como tarefa simples; ausência de planejamento formal; ausência de registro obrigatório em `TAREFA_ATUAL.md`; ausência de delegação; autonomia no escopo autorizado; validação proporcional com evidência observável; reconhecimento de que o catálogo de skills ainda estava vazio.
- A primeira tentativa de verificar diretamente o contexto inicial foi bloqueada pelo provedor do modelo. A segunda tentativa apresentou comportamento operacional favorável.
- Não se declara comprovação direta de carregamento automático do `AGENTS.md`, porque as operações de leitura dessa sessão não foram inspecionadas.
- Aceitação operacional não equivale a APROVADO formal de carregamento do `AGENTS.md`.

| Decisão | Estado |
|---|---|
| Encerramento da Fase 1 | autorizado |
| Checkpoint Git local G1 | autorizado; sem push |
| Fase 2 | autorizada após o G1 |
| Fase 3 | não autorizada |
| Checkpoint G2 | somente após aceite humano da Fase 2 |
| Push | não autorizado |

Hash do G1: `46fe79791d4b1e832608f4ed49feeaf5b19fd222`.

## 2026-12-24 — Implementação da Fase 2

A Fase 2 implementa o núcleo: `task-planning`, `quality-gate` e `session-handoff`.

O dogfooding oficial dessas skills permanece desabilitado até o aceite humano da Fase 2. G2 não foi realizado. A Fase 3 não foi iniciada.

## 2026-12-24 — Aceite operacional da Fase 2 e autorização da Fase 3

Origem: autorização humana. O responsável humano aceitou operacionalmente o núcleo e autorizou o encerramento da Fase 2, o checkpoint Git local G2, o dogfooding do núcleo e a implementação integral da Fase 3.

Limitações registradas no aceite:

- Os três ajustes da revisão foram realizados. O validador estrutural foi aprovado e 13 testes automatizados passaram.
- Os quatro cenários comportamentais A–D foram executados pelo responsável humano em ambiente descartável. As evidências foram avaliadas externamente.
- O ambiente descartável não possuía Git.
- Não se declara inspeção dos prints nesta sessão.
- Não se declara comprovação direta de acionamento automático de `task-planning` e `quality-gate` ou seletividade absoluta.
- Aceitação operacional não equivale a APROVADO formal de descoberta ou seletividade.

| Decisão | Estado |
|---|---|
| Encerramento da Fase 2 | autorizado |
| Checkpoint Git local G2 | autorizado e realizado; sem push |
| Dogfooding do núcleo | habilitado |
| Fase 3 | autorizada após o G2 |
| Fase 4 | não autorizada |
| Checkpoint G3 | somente após aceite humano da Fase 3 |
| Push | não autorizado |

Hash do G2: `165d1f57210008c7d28c0ccc9f4d831383c61760`.

## 2026-12-24 — Implementação da Fase 3

A Fase 3 implementa `architecture`, `database-design` e `api-design`.

G3 não foi realizado. A Fase 4 não foi iniciada.

## 2026-12-27 — Curadoria definitiva e instalação em lote

Origem: aprovação humana. O roadmap autoral anterior foi suspenso. A curadoria definitiva foi aprovada com os ajustes do pedido de instalação: agents sob demanda, preparação do template e avaliação pontual de componentes de stack.

| Decisão | Estado |
|---|---|
| Checkpoint local da Fase 3 | realizado: `6e1e4d049c21fc511175ff8cca66e7f23e2f45f8` |
| Núcleo autoral | mantido |
| Skills de desenho autorais | substituídas pelos originais após o checkpoint |
| Agents customizados | um por responsabilidade, em `.cursor/agents/` |
| Isolamento de subagent | continua não comprovado; uso sob demanda |
| `observability-engineer` | pendente por licença |
| LangGraph, FastAPI, Next.js | não instalados neste lote |
| Push e publicação | não autorizados |
| Licença própria | continua pendente |

## Pendências que não viraram autorização

- Publicação do repositório.
- Decisão final da licença própria.
- Isolamento técnico de subagents.
- Experimento C3.
- Cópia de componentes com licença ainda incerta.
