livros = []


def menu():
    print("\nSISTEMA DE BIBLIOTECA")
    print("1 - Cadastrar livro")
    print("2 - Listar livros")
    print("3 - Emprestar livro")
    print("4 - Devolver livro")
    print("5 - Remover livro")
    print("6 - Buscar livro")
    print("7 - Sair")


while True:
    menu()

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        titulo = input("Título: ").strip()
        autor = input("Autor: ").strip()
        ano = input("Ano: ").strip()

        livros.append({
            "titulo": titulo,
            "autor": autor,
            "ano": ano,
            "disponivel": True
        })

        print("Livro cadastrado com sucesso.")

    elif opcao == "2":
        if not livros:
            print("Nenhum livro cadastrado.")
        else:
            print("\n====== LIVROS ======")
            for i, livro in enumerate(livros, start=1):
                status = "Disponível" if livro["disponivel"] else "Emprestado"
                print(f"\n{i}")
                print(f"Título: {livro['titulo']}")
                print(f"Autor: {livro['autor']}")
                print(f"Ano: {livro['ano']}")
                print(f"Status: {status}")

    elif opcao == "3":
        if not livros:
            print("Nenhum livro cadastrado.")
            continue

        indice = int(input("Número do livro: ")) - 1

        if 0 <= indice < len(livros):
            if livros[indice]["disponivel"]:
                livros[indice]["disponivel"] = False
                print("Livro emprestado.")
            else:
                print("Livro já está emprestado.")
        else:
            print("Livro inválido.")

    elif opcao == "4":
        if not livros:
            print("Nenhum livro cadastrado.")
            continue

        indice = int(input("Número do livro: ")) - 1

        if 0 <= indice < len(livros):
            if not livros[indice]["disponivel"]:
                livros[indice]["disponivel"] = True
                print("Livro devolvido.")
            else:
                print("Livro já está disponível.")
        else:
            print("Livro inválido.")

    elif opcao == "5":
        if not livros:
            print("Nenhum livro cadastrado.")
            continue

        indice = int(input("Número do livro: ")) - 1

        if 0 <= indice < len(livros):
            livros.pop(indice)
            print("Livro removido.")
        else:
            print("Livro inválido.")

    elif opcao == "6":
        busca = input("Digite o título: ").strip().lower()

        encontrado = False

        for livro in livros:
            if busca in livro["titulo"].lower():
                status = "Disponível" if livro["disponivel"] else "Emprestado"
                print("\nLivro encontrado")
                print(f"Título: {livro['titulo']}")
                print(f"Autor: {livro['autor']}")
                print(f"Ano: {livro['ano']}")
                print(f"Status: {status}")
                encontrado = True

        if not encontrado:
            print("Livro não encontrado.")

    elif opcao == "7":
        print("Sistema encerrado.")
        break

    else:
        print("Opção inválida.")