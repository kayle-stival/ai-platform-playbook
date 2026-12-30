---
title: "Três prompts para dividir o CLAUDE.md por pasta"
lang: pt-BR
version: 2.3
updated: 2026-12-28
status: published
---

# Três prompts para dividir o CLAUDE.md por pasta

Faça um commit do estado atual e abra a sessão na raiz do projeto, de preferência em plan mode, em que o Claude analisa e propõe um plano antes de editar. Use os dois primeiros prompts em sequência, na mesma sessão. O terceiro serve para quando surgir uma pasta nova.

## Etapa 1: descobrir o que existe hoje

```text
Liste todos os CLAUDE.md deste projeto, com o número de linhas de cada um.
Numere as regras e informe o total.
Para cada regra, diga se ela vale para o projeto inteiro, para uma pasta
ou para algumas pastas (e quais).
Aponte as regras repetidas e as contraditórias.
Aponte também as regras que não podem falhar de jeito nenhum.
Não altere nada. Mostre o resultado e espere o meu OK.
```

Decida qual regra fica em cada contradição antes de seguir. Separe as regras que não podem falhar: elas continuam no `CLAUDE.md`, mas precisam também de permissão, hook ou isolamento, porque o `CLAUDE.md` orienta e não bloqueia.

## Etapa 2: propor a divisão

```text
Organize os CLAUDE.md deste projeto por pasta.
Na raiz, deixe só as regras gerais, as que valem para mais de uma pasta
(dizendo quais) e um mapa das pastas.
Em cada pasta, comece com uma linha que aponta para o CLAUDE.md da raiz
e deixe só as regras daquela pasta.
Cada arquivo deve ter menos de 200 linhas.

Antes de mostrar o plano, confira e corrija:
- toda regra do levantamento tem um destino ou um motivo para sair
- nenhuma regra geral se repete em uma pasta
- nenhuma regra de uma pasta só ficou na raiz

Mostre o plano: para cada regra, de qual arquivo ela sai e em qual ela fica.
No fim, mostre quantas regras havia no levantamento, quantas ficaram
e quais saíram, com o motivo.
Espere o meu OK antes de alterar.
```

O número de regras do levantamento deve ser igual à soma das que ficaram e das que saíram. Se a conta não fechar, peça o plano de novo. Se estiver certo, aprove.

No plan mode, cada resposta termina com um menu. As opções que começam com "Yes" aprovam o plano e liberam a edição: use só no fim da etapa 2. Antes disso, responda e cole o próximo prompt na última opção, que mantém o planejamento.

## Quando surgir uma pasta nova

```text
Crie um CLAUDE.md na pasta <nome>/, no mesmo padrão das outras pastas:
uma linha que aponta para o CLAUDE.md da raiz e só as regras dessa pasta, que são:
- <regra 1>
- <regra 2>
Acrescente a pasta ao "Mapa das pastas" do CLAUDE.md da raiz.
Mostre o plano e espere o meu OK antes de alterar.
```
