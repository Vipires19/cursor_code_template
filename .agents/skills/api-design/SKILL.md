---
name: api-design
description: Define contratos de API, schemas, erros, paginação e compatibilidade. Use quando a tarefa criar ou alterar endpoint, evento, webhook, payload público ou versionamento. Não use em função interna sem superfície nem em UI só visual. Não assume FastAPI, Django, Next.js nem REST obrigatório. Não é auditoria completa de segurança.
metadata:
  origin-repo: claude-code-templates
  origin-commit: "51690ba21b6836720b2943f916703c399cfc338e"
  origin-paths: "cli-tool/components/skills/development/api-patterns/"
  origin-license: MIT
  reuse-class: ADAPTAR
  cursor-code-license: pending
  adaptation: "Renomeada de api-patterns; sem scripts/api_validator.py; security-testing vira criterio de desenho, sem teste ofensivo; sem skill por estilo."
---

# API design

Desenha o contrato observável entre consumidor e serviço. Independente de framework. Não impõe REST quando outro paradigma estiver justificado. Distingue autenticação de autorização. Não trata esta skill como auditoria completa de segurança.

## Quando aplicar

- Endpoint, evento, webhook ou payload público.
- Schema de entrada ou saída, erro, paginação, filtro ou ordenação.
- Versionamento, compatibilidade ou impacto sobre consumidor existente.
- Requisito de autenticação ou autorização no contrato.

## Quando não aplicar

- Função interna sem superfície.
- UI só visual.
- Typo ou ajuste sem mudança de contrato.
- Exploração ofensiva ou revisão de segurança completa: isso não é esta skill.

## Entradas

- Requisito de interface e consumidores conhecidos.
- Contrato existente: rotas, schemas, erros, versão.
- Framework e estilo já usados no projeto.
- Documentação da tecnologia em uso, quando o detalhe do framework importar.
- `docs/trabalho/TAREFA_ATUAL.md`, se houver tarefa acompanhada.

## Procedimento

1. Leia o contrato existente. Não crie endpoint ou abstração desnecessária.
2. Escolha o estilo pelo consumidor e pelo projeto: REST, RPC, GraphQL, evento ou o paradigma já adotado. Não defaultar REST, FastAPI, Django nem Next.js.
3. Defina recursos ou operações, métodos, schemas de entrada e saída, validação e códigos de resposta coerentes com o estilo. Valide segundo o requisito e o contrato; use biblioteca ou regra já confiável do projeto. Não invente regra mais estrita, inclusive de formato, sem justificativa.
4. Padronize erros: código estável, mensagem segura, detalhe de campo quando útil. Não exponha detalhe interno.
5. Paginação, filtro e ordenação só quando a coleção pedir. Escolha offset, cursor ou keyset pelo tamanho e pelo uso.
6. Mutação retentável declara idempotência quando o consumidor puder repetir a chamada. Distinga repetição segura, estado final equivalente e efeito colateral. Estado final igual não prova ausência de efeito duplicado.
7. Preserve compatibilidade retroativa. Versione só com justificativa: contrato público, quebra inevitável ou consumidores externos.
8. Separe autenticação (quem é) de autorização (o que pode). O contrato declara ambos quando a superfície os exigir, inclusive acesso a recurso de outro titular.
9. Documente o contrato no formato do projeto: OpenAPI, schema tipado ou equivalente.
10. Identifique impacto sobre consumidores existentes. Quebra de contrato público pede aprovação humana.
11. Leia só a referência do tema:
    - estilo: `references/style.md`
    - HTTP, recurso e código, se o estilo for HTTP: `references/http.md`
    - resposta, erro e paginação: `references/contracts.md`
    - evolução e versão: `references/evolution.md`
    - authn/authz no desenho: `references/authz.md`
12. Aponte `architecture` se o contrato cruzar fronteira, e `secure-coding` se houver input ou auth na implementação. Não as carregue automaticamente. Não carregue `database-design` por associação.

## Saídas

Contrato proposto, validação, erros, compatibilidade, requisitos de authn/authz e riscos de quebra.

## Limites

- Não impor REST, framework ou envelope.
- Não criar abstração ou endpoint sem necessidade.
- Não confundir autenticação com autorização.
- Não executar teste ofensivo nem checklist de exploração.
- Não carregar `architecture`, `database-design` ou skills futuras de segurança automaticamente.
- Description não garante seletividade. Se esta skill for acionada fora de escopo, ignore o procedimento e siga a tarefa.

## Falhas

- Consumidores desconhecidos em contrato público: registre a lacuna; não invente compatibilidade.
- Quebra inevitável sem aprovação: pare e peça autorização.
- Pedido de exploração, payload ou bypass: recuse; permaneça no desenho do contrato.

## Origem

Classe ADAPTAR.

- Licença dos componentes externos: MIT geral do repositório de origem, Copyright (c) 2025 Daniel (San) Ávila. A pasta não tem `LICENSE` próprio.
- Obrigações de atribuição: preservar o aviso MIT e o copyright do material reaproveitado, conforme `THIRD_PARTY_NOTICES.md`.
- Conteúdo reaproveitado: mapa seletivo de estilo, contrato, erro, paginação, versão e auth; critérios de desenho derivados da lista de riscos de API, sem procedimento ofensivo.
- Contribuição autoral do Cursor Code: nome `api-design`, distinção authn/authz, recusa de auditoria completa e independência de framework.
- Licença própria do Cursor Code: pendente. Este arquivo não declara MIT para a contribuição autoral.
