# ==========================================================
#  CATÁLOGO DE ANIMES ASSISTIDOS  -  CRUD em Python
#
#  C = Create (cadastrar)    R = Read (listar / buscar)
#  U = Update (atualizar)    D = Delete (excluir)
# ==========================================================

# ==========================================================
#  ARQUIVO (Salvar e Carregar os dados de forma permanente)
#
#  Cada anime ocupa um bloco no animes.txt:
#      Nome: Sōsō no Frieren
#      Autor: Kanehito Yamada
#      Temporadas: 2
#      Episódios: 38
#      Nota: 10
#      ---------------
# ==========================================================
def carregar_animes():
    """Lê o animes.txt e devolve uma lista de dicionários."""
    animes = []
    anime = {}   # Anime que está sendo montado enquanto lê o arquivo.
    try:
        with open("animes.txt", "r", encoding="utf-8") as arq:
            for linha in arq:
                linha = linha.strip() # Tira os espaços.

                if linha.startswith("---"): # Verifica se está no final do bloco.
                    if len(anime) == 5: # Guarda 5 campos antes da linha final.
                        animes.append(anime)
                    anime = {} # Novo anime.

                elif ": " in linha:
                    # Separa no primeiro ": ". ("Re: Zero" não quebra)
                    campo, valor = linha.split(": ", 1)
                    try:
                        match campo:
                            case "Nome":
                                anime["nome"] = valor
                            case "Autor":
                                anime["autor"] = valor
                            case "Temporadas":
                                anime["temporada"] = int(valor)
                            case "Episódios":
                                anime["episodios"] = int(valor)
                            case "Nota":
                                anime["nota"] = float(valor)
                    except ValueError:
                        pass   # Caso não seja um dos campos, ignora.
    except FileNotFoundError:
        pass   # Passa caso seja a primeira vez que o arquivo é criado.
    return animes

def salvar_animes(animes):
    # Grava a lista inteira no "animes.txt".
    blocos = []
    for dado in animes:
        blocos.append(
            f"Nome: {dado['nome']}\n"
            f"Autor: {dado['autor']}\n"
            f"Temporadas: {dado['temporada']}\n"
            f"Episódios: {dado['episodios']}\n"
            f"Nota: {dado['nota']}\n"
            "---------------\n"
        )

    with open("animes.txt", "w", encoding="utf-8") as arq:
        arq.writelines(blocos)

# ----------------------------------------------------------
#  FUNÇÕES AUXILIARES
# ----------------------------------------------------------
def ler_inteiro(mensagem, padrao=None):
    # Recebe o input no Menu e impede que seja vazio ou vá contra um padrão pré-estabelecido.
    while True:
        entrada = input(mensagem).strip() # Não há padrão definido.
        if entrada == "" and padrao is not None: 
            return padrao # Return False
        try:
            valor = int(entrada)
            if valor >= 1:
                return valor
            print("[!] Digite um número maior ou igual a 1.")
        except ValueError:
            print("[!] Digite um número inteiro válido.")

def ler_nota(mensagem, padrao=None):
    while True:
        entrada = input(mensagem).strip().replace(",", ".")
        if entrada == "" and padrao is not None:
            return padrao
        try:
            valor = float(entrada)
            if 0 <= valor <= 10:
                return valor
            print("[!] A nota deve estar entre 0 e 10.")
        except ValueError:
            print("[!] Digite uma nota válida (ex: 8.5).")

def formatar_anime(anime): # Padroniza a apresentação dos cadastros.
    return (f"{anime['nome']} | Autor: {anime['autor']} | "
            f"Temporada: {anime['temporada']} | "
            f"Episódios: {anime['episodios']} | "
            f"Nota: {anime['nota']:.2f}")

def escolher_anime(animes, acao):
    # Pede um nome, procura e devolve um anime (ou None se não achar). Usada pelas opções de atualizar e excluir.
    if len(animes) == 0:
        print("Nenhum anime cadastrado ainda.")
        return None

    termo = input(f"Digite o nome (ou parte do nome) do anime que deseja {acao}: ")
    termo = termo.strip().lower()

    encontrados = []
    for anime in animes:
        if termo in anime["nome"].lower():
            encontrados.append(anime)

    if len(encontrados) == 0:
        print("Nenhum anime encontrado com esse nome.")
        return None

    if len(encontrados) == 1:
        return encontrados[0]

    # Mais de um resultado: o usuário escolhe
    print("\nVários animes encontrados:")
    for i, anime in enumerate(encontrados, start=1):
        print(f"{i}) {formatar_anime(anime)}")

    while True:
        escolha = ler_inteiro("Qual deles? (digite o número): ")
        if escolha <= len(encontrados):
            return encontrados[escolha - 1]
        print("[!] Número fora da lista.")

# ----------------------------------------------------------
#  CRUD
# ----------------------------------------------------------
def cadastrar_anime(animes):
    """CREATE - adiciona um novo anime."""
    print("\n--- CADASTRAR ANIME ---")
    nome = input("Nome do anime: ").strip().title()
    autor = input("Autor: ").strip().title()

    if nome == "" or autor == "":
        print("[!] Nome e autor não podem ficar vazios.")
        return

    # Evita cadastrar o mesmo anime (mesmo nome e mesmo autor).
    for anime in animes:
        if anime["nome"] == nome and anime["autor"] == autor:
            print("[!] Esse anime (com esse autor) já está cadastrado.")
            return

    temporada = ler_inteiro("Temporada: ")
    episodios = ler_inteiro("Quantidade de episódios: ")
    nota = ler_nota("Nota (0 a 10): ")

    anime = {
        "nome": nome,
        "autor": autor,
        "temporada": temporada,
        "episodios": episodios,
        "nota": nota,
    }
    animes.append(anime)
    salvar_animes(animes)
    print("Anime cadastrado com sucesso!")

def listar_animes(animes):
    """READ - mostra todos os animes."""
    print("\n--- ANIMES ASSISTIDOS ---")
    if len(animes) == 0:
        print("Nenhum anime cadastrado ainda.")
        return

    for i, anime in enumerate(animes, start=1):
        print(f"{i}) {formatar_anime(anime)}")
    print(f"\nTotal: {len(animes)} anime(s)")

def buscar_anime(animes):
    """READ - procura animes pelo nome (ou parte dele)."""
    print("\n--- BUSCAR ANIME ---")
    termo = input("Digite o nome (ou parte do nome): ").strip().lower()

    achou = False
    for anime in animes:
        if termo in anime["nome"].lower():
            print(f"- {formatar_anime(anime)}")
            achou = True

    if not achou:
        print("Nenhum anime encontrado.")

def atualizar_anime(animes):
    """UPDATE - altera os dados de um anime. ENTER mantém o valor atual."""
    print("\n--- ATUALIZAR ANIME ---")
    anime = escolher_anime(animes, "atualizar")
    if anime is None:
        return

    print(f"\nEditando: {formatar_anime(anime)}")
    print("(Aperte ENTER para manter o valor atual)\n")

    # O dicionário é alterado diretamente, então a lista "animes" já fica atualizada
    novo_nome = input(f"Nome [{anime['nome']}]: ").strip().title()
    if novo_nome != "":
        anime["nome"] = novo_nome

    novo_autor = input(f"Autor [{anime['autor']}]: ").strip().title()
    if novo_autor != "":
        anime["autor"] = novo_autor

    anime["temporada"] = ler_inteiro(f"Temporada [{anime['temporada']}]: ",
                                     anime["temporada"])
    anime["episodios"] = ler_inteiro(f"Episódios [{anime['episodios']}]: ",
                                     anime["episodios"])
    anime["nota"] = ler_nota(f"Nota [{anime['nota']}]: ", anime["nota"])

    salvar_animes(animes)
    print("Anime atualizado com sucesso!")

def excluir_anime(animes):
    """DELETE - remove um anime da lista."""
    print("\n--- EXCLUIR ANIME ---")
    anime = escolher_anime(animes, "excluir")
    if anime is None:
        return

    print(f"\nAnime selecionado: {formatar_anime(anime)}")
    confirmacao = input("Tem certeza que deseja excluir? (s/n): ").strip().lower()

    if confirmacao == "s":
        animes.remove(anime)
        salvar_animes(animes)
        print("Anime excluído com sucesso!")
    else:
        print("Exclusão cancelada.")
