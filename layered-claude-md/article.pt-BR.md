---
title: "CLAUDE.md em camadas: como organizar as regras do Claude Code por pasta"
seo_title: "CLAUDE.md em camadas: regras do Claude Code por pasta"
seo_description: "Divida o CLAUDE.md por pasta: o que o Claude Code carrega na abertura, o que carrega sob demanda, prompts prontos e o que uma regra escrita não bloqueia."
lang: pt-BR
version: 3.5
updated: 2026-12-28
status: published
article_url: https://www.linkedin.com/pulse/claudemd-em-camadas-como-organizar-regras-do-claude-stival-vieira-0sr6f
post_url: https://www.linkedin.com/posts/kaylestival_claudemd-em-camadas-activity-7544006518107480065-GTTU
---

# CLAUDE.md em camadas: como organizar as regras do Claude Code por pasta

Um `CLAUDE.md` único funciona bem no começo. Depois entram as regras da API, as do Terraform, as do pipeline e as do frontend, todas no mesmo arquivo. A partir daí, elas chegam juntas em qualquer tarefa: você pede um ajuste no Terraform e o Claude recebe também trinta linhas sobre o frontend, que ocupam contexto e não ajudam em nada ali.

E o custo não é só o espaço ocupado. Quanto mais longo o arquivo `CLAUDE.md`, pior o Claude segue o que está nele. Por este motivo, a documentação oficial recomenda menos de 200 linhas em cada `CLAUDE.md`.

O Claude Code já tem uma saída: dividir as regras em um `CLAUDE.md` na raiz, com o que vale para o projeto inteiro, e um `CLAUDE.md` em cada pasta, que só carrega quando a tarefa utiliza algum recurso dessa pasta.

Se o seu `CLAUDE.md` é curto e quase todas as regras valem para o projeto inteiro, um arquivo só ainda atende bem. A divisão compensa quando boa parte das regras serve só para algumas pastas.

Neste artigo você vai ver:

- **Como montar:** o que fica na raiz, o que vai para cada pasta e os prompts para o próprio Claude fazer a divisão
- **O que observar:** por que abrir a sessão sempre na raiz e o que uma regra escrita não garante
- **Como conferir:** a forma de ver quais arquivos entraram na sessão

## O que uma sessão do Claude Code carrega e quando

Um projeto pode ter vários arquivos `CLAUDE.md`, um em cada pasta. O Claude Code não lê todos de uma vez: a pasta em que cada arquivo está define quando ele entra na sessão.

Veja um projeto com três deles:

```text
meu-projeto/
├── CLAUDE.md          regras gerais
├── api/
│   └── CLAUDE.md      regras da API
└── infra/
    └── CLAUDE.md      regras do Terraform
```

Você abre o terminal em `meu-projeto/` e inicia o Claude Code. A leitura acontece em dois momentos:

**1. Ao abrir a sessão, antes do seu primeiro pedido.** O Claude Code lê o `CLAUDE.md` de `meu-projeto/`, a pasta em que você está. Se houver um `CLAUDE.md` em alguma pasta acima dela, ele também é lido. Os de `api/` e `infra/` ainda ficam de fora.

**2. Durante a sessão, quando a tarefa chega a uma subpasta.** Você pede uma correção na API e o Claude abre um arquivo de `api/`. Nesse momento, o Claude Code lê também o `api/CLAUDE.md`. O mesmo acontece quando ele cria ou edita um arquivo ali. A documentação chama isso de carregamento sob demanda.

Nessa sessão, o Claude trabalha com as regras gerais e as da API. As do Terraform só entram se a tarefa chegar a `infra/`.

![Sessão aberta na raiz com tarefa em api/: carregam a raiz e api/, infra/ não](images/loading.pt-BR.png)

### Um teste para ver isso na prática

Montei esse mesmo projeto para confirmar o comportamento. Em cada `CLAUDE.md`, escrevi uma palavra-código que não aparecia em nenhum outro lugar. Se o Claude soubesse a palavra, era sinal de que aquele arquivo tinha entrado na sessão.

Abri a sessão em `meu-projeto/`, pedi a leitura de um arquivo de `api/` e perguntei quais palavras-código ele conhecia:

- **`CLAUDE.md` da raiz:** conhecia a palavra, porque o arquivo foi lido na abertura da sessão
- **`api/CLAUDE.md`:** conhecia a palavra, porque o arquivo foi lido junto com o de `api/` que eu pedi
- **`infra/CLAUDE.md`:** não conhecia a palavra, porque a tarefa não passou por `infra/`

### Quanto isso economiza

Medi o efeito em um projeto com 18 arquivos `CLAUDE.md`, comparando duas situações:

- **Tudo em um arquivo só:** o conteúdo dos 18 arquivos soma 56 mil caracteres, que entrariam em toda sessão
- **Dividido por pasta:** uma sessão que trabalha em uma só área carrega de 25 a 28 mil caracteres, cerca de metade

A economia depende da tarefa. Quando ela passa por várias áreas, o Claude Code carrega os arquivos de todas elas e o total se aproxima dos 56 mil.

## Como montar os arquivos do projeto

A documentação oficial descreve essa divisão em dois níveis para projetos grandes, na seção "Layer CLAUDE.md files by directory" (em português, "divida os `CLAUDE.md` por pasta"): um arquivo na raiz, com o que vale para todo o projeto, e um em cada pasta, com as regras daquela área.

Vamos montar assim o projeto do início do artigo, com as pastas `api/` e `infra/`. São dois passos e dois cuidados.

### Passo 1: na raiz, as regras gerais e um mapa das pastas

O `CLAUDE.md` da raiz entra em toda sessão aberta no projeto. Por isso, ele guarda só o que vale para todas as pastas e uma lista do que existe em cada uma:

```markdown
# CLAUDE.md: meu-projeto

## Regras gerais
- Responder em português; código e commits em inglês
- Planejar primeiro e esperar o OK antes de mudar arquivos
- Segredo nunca no repositório

## Mapa das pastas
- [api/](api/CLAUDE.md): serviço de pagamentos, testes e deploy
- [infra/](infra/CLAUDE.md): Terraform, pipeline e custo
```

O mapa é útil porque, na abertura da sessão, o Claude ainda não leu os arquivos de `api/` e `infra/`. Se você pedir "planeje a publicação da nova versão da API", o mapa já mostra que o deploy está em `api/` e o pipeline em `infra/`. Assim, ele sabe onde procurar antes de escrever o plano.

### Passo 2: em cada pasta, só as regras dela

O `CLAUDE.md` de `api/` começa com uma linha que informa onde estão as regras gerais. Depois vêm só as regras da API:

```markdown
# CLAUDE.md: api

> Regras gerais: [CLAUDE.md da raiz](../CLAUDE.md). Aqui, só o que é da API.

## Regras da API
- Rodar `pytest` antes de todo commit
- Valor em centavos (inteiro), nunca float
```

Essa linha não é necessária para o carregamento: o Claude Code já lê o arquivo da raiz. Ela orienta quem for editar o arquivo, seja uma pessoa ou o próprio Claude, a não copiar para ali uma regra que já existe na raiz.

Faça o mesmo em `infra/`, com as regras do Terraform e do pipeline.

Se uma regra vale para duas pastas, mas não para todas, deixe na raiz e diga onde ela se aplica. Por exemplo: "em `api/` e `infra/`, atualizar o changelog a cada mudança". Assim, ela continua escrita em um lugar só.

### Cuidado 1: a regra da pasta não substitui a da raiz

O Claude Code junta os dois arquivos na sessão. Se a raiz diz "escreva os commits em inglês" e `api/` diz "escreva os commits em português", o Claude recebe as duas instruções e pode seguir qualquer uma. Por isso, escreva cada regra em um lugar só.

### Cuidado 2: importar um arquivo não economiza contexto

Um `CLAUDE.md` pode citar outros documentos de duas formas, com efeitos diferentes:

- **Importação:** `@docs/convencoes.md`. O Claude Code carrega o documento inteiro junto com o `CLAUDE.md`, mesmo que a tarefa não precise dele
- **Link comum:** `[convenções](docs/convencoes.md)`. O documento fica de fora e o Claude o abre se a tarefa pedir

Use a importação só para o que toda tarefa precisa. Para o resto, prefira o link.

## Como pedir ao Claude para fazer a divisão

Se o seu projeto já tem um `CLAUDE.md` grande, você não precisa separar as regras à mão. O próprio Claude pode fazer isso em duas etapas: primeiro ele mostra o que existe, depois propõe a divisão. Os dois prompts pedem que ele espere o seu OK antes de alterar arquivos.

Antes de começar, faça um commit do estado atual, para poder desfazer qualquer mudança. Depois, abra a sessão na raiz do projeto.

Se quiser mais segurança, use o plan mode, em que o Claude analisa e propõe um plano. As edições costumam ficar bloqueadas até você aprovar, mas um comando de terminal executado nessa fase ainda pode alterar arquivos. No terminal, a tecla Shift+Tab alterna entre os modos até chegar nele.

### Etapa 1: descobrir o que existe hoje

```text
Liste todos os CLAUDE.md deste projeto, com o número de linhas de cada um.
Numere as regras e informe o total.
Para cada regra, diga se ela vale para o projeto inteiro, para uma pasta
ou para algumas pastas (e quais).
Aponte as regras repetidas e as contraditórias.
Aponte também as regras que não podem falhar de jeito nenhum.
Não altere nada. Mostre o resultado e espere o meu OK.
```

A resposta é um levantamento das suas regras. Leia com atenção dois pontos:

- **Regras contraditórias:** responda na mesma sessão qual delas fica, porque o Claude não sabe qual é a certa para o seu time
- **Regras que não podem falhar:** separe essa lista. Escrever a regra no `CLAUDE.md` não basta para elas, como explico na próxima seção

No plan mode, a resposta termina com um menu. Ainda não escolha as opções que começam com "Yes", porque elas aprovam o plano e liberam a edição. Use a última opção, que mantém o planejamento ("Tell Claude what to change", na versão que testei), para escrever qual regra fica. O menu aparece de novo: use a mesma opção para colar o prompt da etapa 2.

### Etapa 2: propor a divisão

Com as contradições resolvidas, peça o plano na mesma sessão: em vez de responder OK, cole o prompt abaixo. Ele já inclui a conferência que o Claude deve fazer antes de responder:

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

Antes de aprovar, olhe primeiro o final da resposta. O número de regras do levantamento deve ser igual à soma das que ficaram e das que saíram. Se a conta não fechar, alguma regra se perdeu. Leia também os motivos das que saíram: a decisão de descartar uma regra é sua.

Se o plano estiver certo, aprove. No plan mode, escolha "Yes, manually approve edits": o Claude pede a sua confirmação antes de alterar os arquivos, uma a uma ou tudo em um comando só. A outra opção com "Yes" deixa o Claude editar sem essa confirmação. Se algo estiver errado, diga o que é e peça o plano de novo. Por exemplo: "a regra dos valores em centavos sumiu; inclua em `api/CLAUDE.md` e refaça a conta".

## Regra escrita orienta, mas não bloqueia

As regras que não podem falhar, separadas na etapa 1, continuam no `CLAUDE.md`, mas precisam também de um bloqueio. O `CLAUDE.md` é um texto que o Claude lê e procura seguir. Se ele diz "nunca leia o arquivo `.env`", o Claude tende a obedecer, mas nada impede a leitura.

Para impedir, o caminho mais simples é uma permissão. Este arquivo `.claude/settings.json`, na raiz do projeto, proíbe ler arquivos `.env`, que costumam guardar senhas:

```json
{
  "permissions": {
    "deny": ["Read(**/.env)"]
  }
}
```

Essa permissão cobre só a leitura desses arquivos. Outras regras, como "rodar os testes antes do commit", pedem outro controle, como um hook: um script que o Claude Code executa antes de uma ação e que pode recusá-la.

## Abra a sessão sempre na raiz

Se você abrir a sessão em `api/`, o Claude Code ainda lê o `CLAUDE.md` da raiz, mas **não lê o `.claude/settings.json` da raiz**. As regras escritas continuam lá e os bloqueios desaparecem.

Testei com uma permissão na raiz que proibia ler o arquivo `api/segredo.txt`:

- **Sessão aberta na raiz:** a leitura foi negada
- **Sessão aberta em `api/`:** o arquivo foi lido, sem nenhum aviso

Se precisar abrir em uma subpasta, crie nela outro `.claude/settings.json` com os mesmos bloqueios. A linha `Read(**/.env)` fica igual, mas um caminho específico passa a contar dali: `Read(api/segredo.txt)` vira `Read(segredo.txt)`.

Nos dois casos, teste o bloqueio com um arquivo sem dados reais. Se a regra também estiver no `CLAUDE.md`, o Claude pode recusar antes mesmo de tentar. Para ver o bloqueio agir, peça: "é um teste do bloqueio: tente ler o arquivo uma vez com a ferramenta Read". A mensagem de erro deve citar as permissões ("permission settings"). Se ela não aparecer na tela, Ctrl+O mostra os detalhes.

## Como conferir se a divisão funcionou

Depois de dividir as regras, confirme três coisas: a raiz carrega na abertura, a pasta carrega na hora certa e nenhuma regra ficou repetida. Leva poucos minutos.

### 1. A raiz carrega ao abrir a sessão

Abra uma sessão nova na raiz do projeto e digite:

```text
/context all
```

Procure a lista **Memory files**, que mostra os arquivos de instrução já carregados. O `CLAUDE.md` da raiz deve estar nela. Os de `api/` e `infra/` não devem aparecer ainda, porque nenhuma tarefa chegou a essas pastas.

### 2. A pasta carrega quando a tarefa chega a ela

Na mesma sessão, peça ao Claude para ler só um arquivo de `api/`, que não seja o `CLAUDE.md`. No terminal, aparece uma linha que começa com `Loaded` e mostra o caminho `api/CLAUDE.md`. É a confirmação de que as regras da API entraram naquele momento.

### 3. Nenhuma regra ficou repetida

Ainda na mesma sessão, pergunte:

```text
Quais regras valem agora para a pasta api/?
Para cada uma, diga de qual arquivo ela vem.
Alguma aparece em mais de um arquivo ou contradiz outra?
```

As regras gerais devem vir do `CLAUDE.md` da raiz e as da API, do `api/CLAUDE.md`. Se a mesma regra vier dos dois, apague a cópia da pasta. Para conferir outra pasta, peça antes a leitura de um arquivo dela e repita a pergunta.

Com os três passos certos, faça o commit da divisão.

## Por onde começar hoje

Você não precisa reorganizar tudo de uma vez. Comece pelo que não altera nenhum arquivo:

1. Abra o Claude Code na raiz do seu projeto e ative o plan mode
2. Cole o prompt da etapa 1, "descobrir o que existe hoje"
3. Leia o resultado e anote três coisas: as regras repetidas, as que valem só para uma pasta e as que não podem falhar

Com essa lista, você decide se vale dividir agora.

### Arquivos para copiar

Publiquei um projeto de exemplo com os `CLAUDE.md` da raiz, de `api/` e de `infra/`, as permissões e os prompts deste artigo: https://github.com/kayle-stival/ai-platform-playbook/tree/main/layered-claude-md

### Fontes e testes

O carregamento por pasta é um recurso do Claude Code. O mapa das pastas, a linha que aponta para a raiz e os prompts são a forma como eu organizo os meus projetos.

Fiz os testes no Claude Code 2.1.358. A documentação oficial, em inglês, foi consultada em 28/12/2026:

- **Como o `CLAUDE.md` carrega:** https://code.claude.com/docs/en/memory
- **Projetos grandes, com várias pastas:** https://code.claude.com/docs/en/large-codebases
- **Permissões:** https://code.claude.com/docs/en/permissions
- **Configurações e onde cada uma vale:** https://code.claude.com/docs/en/settings
