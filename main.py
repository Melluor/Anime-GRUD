from functions import *
# ==========================================================
#  CATÁLOGO DE ANIMES ASSISTIDOS  -  CRUD em Python
#
#  C = Create (cadastrar)    R = Read (listar / buscar)
#  U = Update (atualizar)    D = Delete (excluir)
# ==========================================================

# ==========================================================
#  ARQUIVO (Salvar e Carregar os dados de forma permanente)

#   Cada anime ocupa um bloco no animes.txt:
#      Nome: Sōsō no Frieren
#      Autor: Kanehito Yamada
#      Temporadas: 2
#      Episódios: 38
#      Nota: 10
#      ---------------
# ==========================================================
animes = carregar_animes()   #Carrega o que foi salvo ao abrir o programa.

while True:
    print("""
========== CATÁLOGO DE ANIMES ==========
1 - Cadastrar anime
2 - Listar animes
3 - Buscar anime por nome
4 - Atualizar anime
5 - Excluir anime
0 - Sair
========================================""")
    try:
        opcao = int(input("Escolha uma opção: "))
    except ValueError:
        print("[!] Digite apenas números inteiros!")
        continue

    match opcao:
        case 1:
            cadastrar_anime(animes)
        case 2:
            listar_animes(animes)
        case 3:
            buscar_anime(animes)
        case 4:
            atualizar_anime(animes)
        case 5:
            excluir_anime(animes)
        case 0:
            print("Até logo!")
            break
        case _:
            print("[!] Opção inválida. Escolha uma opção do menu.")
