# Catálogo de Animes Assistidos

Sistema de **CRUD** (Create, Read, Update, Delete) em Python para guardar os animes que já assistimos. Os dados ficam salvos em um arquivo `.txt`, então continuam lá mesmo depois de fechar o programa.

## Equipe

- Gabriel Nunes (Melluor)

---

## O que a equipe escolheu

| Item | Escolha |
|------|---------|
| **Tema** | Um local para guardar animes já assistidos |
| **Linguagem** | Python 3.10 ou superior (por causa do `match/case`) |
| **Estrutura de dados** | Lista de **dicionários** |
| **Campos de cada anime** | Nome, Autor, Temporada, Quantidade de episódios e Nota |
| **Armazenamento** | Arquivo externo `animes.txt` (criado automaticamente) |
| **Menu** | `match/case` com número inteiro, fora de qualquer função `def` |

## Estrutura do projeto

```
.
├── main.py          # Menu principal (match/case) e início do programa
├── functions.py     # Todas as funções (arquivo, auxiliares e CRUD)
├── animes.txt       # Criado automaticamente no primeiro cadastro
└── README.md
```

## Como executar

Abra o terminal **dentro da pasta do projeto** e rode:

```bash
python main.py
```

> **Atenção:** o `animes.txt` é criado na pasta onde o comando é executado. Se o programa for aberto a partir de outra pasta, ele cria (e lê) outro arquivo, e os animes cadastrados antes "somem". Por isso, sempre rode dentro da pasta do projeto.

## Menu

| Opção | O que faz | Parte do CRUD |
|-------|-----------|---------------|
| 1 | Cadastrar anime | Create |
| 2 | Listar animes | Read |
| 3 | Buscar anime por nome | Read |
| 4 | Atualizar anime | Update |
| 5 | Excluir anime | Delete |
| 0 | Sair | — |

---

## Explicação dos processos

### 1. Como os dados são representados

Cada anime é um **dicionário**:

```python
{
    "nome": "Sōsō No Frieren",
    "autor": "Kanehito Yamada",
    "temporada": 2,
    "episodios": 38,
    "nota": 10.0,
}
```

Todos os dicionários ficam juntos em uma **lista** chamada `animes`. Para pegar um dado, usamos a chave: `anime["nome"]`.

### 2. O menu (`main.py`)

1. `from functions import *` traz para o `main.py` todas as funções escritas no `functions.py`.
2. `animes = carregar_animes()` lê o arquivo **uma vez**, ao abrir o programa, e guarda tudo na lista.
3. `while True:` repete o menu até o usuário escolher sair.
4. `int(input(...))` fica dentro de um `try/except ValueError`. Se o usuário digitar uma letra, o programa avisa e o `continue` volta ao menu, sem quebrar.
5. O `match opcao:` compara o número digitado com cada `case` e chama a função correspondente.
   - `case 0` mostra a despedida e usa `break` para encerrar o `while`.
   - `case _` é o "qualquer outro valor": avisa que a opção é inválida.

O menu está fora de qualquer função `def`, como o professor pediu.

### 3. Salvar e carregar os dados (`animes.txt`)

Cada anime ocupa um **bloco de linhas** no arquivo, terminado por uma linha de traços:

```
Nome: Sōsō No Frieren
Autor: Kanehito Yamada
Temporadas: 2
Episódios: 38
Nota: 10.0
---------------
```

**`carregar_animes()`** transforma o texto do arquivo de volta em uma lista de dicionários:

1. Cria a lista `animes` e um dicionário `anime` vazio, que será montado aos poucos.
2. Abre o arquivo em modo leitura (`"r"`) com `encoding="utf-8"`, para os acentos e caracteres como "ō" funcionarem.
3. Lê **linha por linha** e usa `.strip()` para tirar espaços e o `\n` do final.
4. Se a linha começa com `---`, o bloco acabou: se o `anime` tem os 5 campos, ele entra na lista, e depois o dicionário é esvaziado para começar o próximo.
5. Se a linha tem `": "`, ela é separada em `campo` e `valor` com `split(": ", 1)`. O `1` faz separar só no **primeiro** `": "`, então um nome como "Re: Zero" não quebra.
6. O `match campo` guarda o valor na chave certa. Temporadas e episódios viram `int()`, e a nota vira `float()`, porque tudo que vem do arquivo é texto.
7. Se a conversão falhar (`ValueError`), o campo é ignorado. Como o anime fica com menos de 5 campos, ele é descartado no passo 4, e uma linha com defeito não derruba o programa.
8. Se o arquivo não existe (`FileNotFoundError`), é a primeira execução, e a função devolve uma lista vazia.

**`salvar_animes()`** faz o caminho contrário:

1. Percorre a lista e monta o texto de cada anime, no mesmo formato mostrado acima.
2. Abre o arquivo em modo escrita (`"w"`), que **apaga o conteúdo antigo** e escreve tudo de novo com `writelines`.
3. É chamada depois de cada cadastro, atualização ou exclusão, então o arquivo está sempre igual à lista.

> O formato usado ao **salvar** precisa ser exatamente o que o **carregar** espera. Se um mudar e o outro não, o programa abre sem reconhecer nada do que foi salvo.

### 4. Funções auxiliares

| Função | O que faz |
|--------|-----------|
| `ler_inteiro(mensagem, padrao=None)` | Pergunta até o usuário digitar um número inteiro maior ou igual a 1. Usa `try/except` para não quebrar com letras. Se `padrao` for informado, apertar ENTER devolve o valor atual (usado na atualização). |
| `ler_nota(mensagem, padrao=None)` | Igual à anterior, mas para a nota: aceita vírgula ou ponto (`replace(",", ".")`) e só valores entre 0 e 10. |
| `formatar_anime(anime)` | Monta uma linha de texto com os dados do anime, para mostrar sempre no mesmo padrão. É usada na listagem, na busca, na escolha, na atualização e na exclusão. |
| `escolher_anime(animes, acao)` | Pede um nome (ou parte dele), procura na lista e devolve **um** anime. Se achar vários (por exemplo, "Naruto" e "Naruto Shippuden"), mostra uma lista numerada para o usuário escolher. Devolve `None` se não achar. Serve para atualizar e excluir. |

### 5. As funções do CRUD

- **Cadastrar (Create) - `cadastrar_anime()`**
  1. Pede nome e autor e aplica `.strip().title()` para padronizar (remove espaços e deixa cada palavra com inicial maiúscula).
  2. Não deixa nome ou autor vazios.
  3. Percorre a lista para impedir o cadastro do mesmo anime (mesmo nome **e** mesmo autor) duas vezes.
  4. Pede temporada, episódios e nota usando as funções auxiliares.
  5. Cria o dicionário, usa `append` para colocar na lista e chama `salvar_animes()`.

- **Listar (Read) - `listar_animes()`**
  Se a lista estiver vazia, avisa. Se não, percorre com `for` e `enumerate` mostrando cada anime numerado e, no final, o total cadastrado.

- **Buscar (Read) - `buscar_anime()`**
  Pede um termo e mostra todos os animes cujo nome **contém** esse termo. Usa `.lower()` nos dois lados para não diferenciar maiúsculas de minúsculas.

- **Atualizar (Update) - `atualizar_anime()`**
  1. Usa `escolher_anime()` para achar o anime.
  2. Mostra os dados atuais e pergunta cada campo novamente, mostrando o valor atual entre colchetes.
  3. Apertar ENTER mantém o valor antigo.
  4. O dicionário é alterado diretamente, então a lista `animes` já fica atualizada, e depois é só chamar `salvar_animes()`.

- **Excluir (Delete) - `excluir_anime()`**
  Usa `escolher_anime()`, mostra o anime escolhido e pede confirmação (`s/n`). Só com `s` ele é removido da lista com `remove()` e o arquivo é salvo de novo.

### 6. Resumo das validações

- O menu só aceita números inteiros (letras não quebram o programa).
- Temporada e episódios: inteiros maiores ou iguais a 1.
- Nota: número entre 0 e 10, aceitando vírgula ou ponto.
- Nome e autor não podem ficar vazios.
- Não é possível cadastrar o mesmo nome com o mesmo autor duas vezes.
- A exclusão pede confirmação.
- Se o arquivo não existir, o programa começa com a lista vazia.
- Linhas com defeito no arquivo são ignoradas.

---

## Dificuldades

### Que a equipe enfrentou

- **Alinhamento de lógica e estruturação do projeto:** decidir como organizar o código (quais funções criar, o que fica no `main.py` e o que fica no `functions.py`) e como as partes se conectam.
- **Criação das verificações e das funções auxiliares:** pensar em tudo que o usuário poderia digitar de errado (letra no lugar de número, campo vazio, nota fora do intervalo) e transformar isso em funções reutilizáveis.
- **Fazer o programa reconhecer os dados salvos:** o formato usado para salvar e o usado para carregar precisaram ficar iguais, senão o arquivo era gravado, mas nada era carregado ao abrir de novo.

---

## Uso de IA

- **IA utilizada:** unicamente o **Claude** (Anthropic).
- **No que ajudou:**
  - Tirar dúvidas sobre conceitos (dicionários, listas, arquivos, `try/except`, `match/case`).
  - Criar versões do código.
  - Melhorar a lógica do programa.
- **Ajustes feitos pela equipe no código:** dividimos o projeto em `main.py` e `functions.py`, passamos a verificar duplicidade por nome e autor, padronizamos os textos com `.title()`, exibimos a nota com duas casas decimais e comentamos o código para entendê-lo e explicá-lo.
