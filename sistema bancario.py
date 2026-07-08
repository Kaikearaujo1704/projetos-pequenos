saldo = 0
extrato = []


def mostrar_menu():
    print("\n====== BANCO ======")
    print("1 - Ver saldo")
    print("2 - Depositar")
    print("3 - Sacar")
    print("4 - Ver extrato")
    print("5 - Transferir")
    print("6 - Sair")


while True:
    mostrar_menu()

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        print(f"\nSaldo atual: R$ {saldo:.2f}")

    elif opcao == "2":
        valor = float(input("Valor do depósito: R$ "))

        if valor > 0:
            saldo += valor
            extrato.append(f"Depósito: +R$ {valor:.2f}")
            print("Depósito realizado com sucesso.")
        else:
            print("Valor inválido.")

    elif opcao == "3":
        valor = float(input("Valor do saque: R$ "))

        if valor <= 0:
            print("Valor inválido.")

        elif valor > saldo:
            print("Saldo insuficiente.")

        else:
            saldo -= valor
            extrato.append(f"Saque: -R$ {valor:.2f}")
            print("Saque realizado com sucesso.")

    elif opcao == "4":
        print("\n====== EXTRATO ======")

        if len(extrato) == 0:
            print("Não houveram operações.")

        else:
            for movimentacao in extrato:
                print(movimentacao)

        print(f"\nSaldo: R$ {saldo:.2f}")

    elif opcao == "5":
        valor = float(input("Valor da transferência: R$ "))
        destino = input("Nome da conta: ")

        if valor <= 0:
            print("Valor inválido.")

        elif valor > saldo:
            print("Saldo insuficiente.")

        else:
            saldo -= valor
            extrato.append(f"Transferência para {destino}: -R$ {valor:.2f}")
            print("Transferência realizada.")

    elif opcao == "6":
        print("Sistema encerrado.")
        break

    else:
        print("Opção inválida.")