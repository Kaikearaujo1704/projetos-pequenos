produtos = []


def menu():
    print("\n====== CONTROLE DE ESTOQUE ======")
    print("1 - Adicionar produto")
    print("2 - Listar produtos")
    print("3 - Buscar produto")
    print("4 - Atualizar quantidade")
    print("5 - Remover produto")
    print("6 - Sair")


while True:
    menu()

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Nome do produto: ").strip()

        existe = False
        for produto in produtos:
            if produto["nome"].lower() == nome.lower():
                existe = True
                break

        if existe:
            print("Produto já cadastrado.")
        else:
            quantidade = int(input("Quantidade: "))
            preco = float(input("Preço: R$ "))

            produtos.append({
                "nome": nome,
                "quantidade": quantidade,
                "preco": preco
            })

            print("Produto cadastrado com sucesso.")

    elif opcao == "2":
        if len(produtos) == 0:
            print("Nenhum produto cadastrado.")
        else:
            print("\n===== PRODUTOS =====")
            for i, produto in enumerate(produtos, start=1):
                print(f"{i}. {produto['nome']}")
                print(f"Quantidade: {produto['quantidade']}")
                print(f"Preço: R$ {produto['preco']:.2f}")
                print("------------------------")

    elif opcao == "3":
        busca = input("Digite o nome do produto: ").strip()

        encontrado = False

        for produto in produtos:
            if produto["nome"].lower() == busca.lower():
                print("\nProduto encontrado")
                print(f"Nome: {produto['nome']}")
                print(f"Quantidade: {produto['quantidade']}")
                print(f"Preço: R$ {produto['preco']:.2f}")
                encontrado = True
                break

        if not encontrado:
            print("Produto não encontrado.")

    elif opcao == "4":
        busca = input("Produto: ").strip()

        encontrado = False

        for produto in produtos:
            if produto["nome"].lower() == busca.lower():
                nova = int(input("Nova quantidade: "))
                produto["quantidade"] = nova
                print("Quantidade atualizada.")
                encontrado = True
                break

        if not encontrado:
            print("Produto não encontrado.")

    elif opcao == "5":
        busca = input("Produto que deseja remover: ").strip()

        removido = False

        for produto in produtos:
            if produto["nome"].lower() == busca.lower():
                produtos.remove(produto)
                removido = True
                print("Produto removido.")
                break

        if not removido:
            print("Produto não encontrado.")

    elif opcao == "6":
        print("Sistema encerrado.")
        break

    else:
        print("Opção inválida.")