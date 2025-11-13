from services.operacoes import deposito, sacar

def exibir_menu(banco):

    while True:

        print("\n===== MENU BANCÁRIO =====")
        print("1 - Criar conta")
        print("2 - Depositar")
        print("3 - Sacar")
        print("4 - Ver saldo")
        print("0 - Sair")
        
        opcao = input("Escolha: ")

        if opcao == "1":
            nome = input("Nome do cliente: ")
            cpf = input("CPF: ")
            numero = int(input("Número da conta: "))

            from models.conta import Conta
            from models.cliente import Cliente

            cliente = Cliente(nome, cpf)
            conta = Conta(numero, cliente)
            banco.adicionar_conta(conta)

            print("Conta criada!")

        elif opcao == "2":
            numero = int(input("Número da conta: "))
            conta = banco.buscar_conta(numero)
            if not conta:
                print("Conta não encontrada!")
                continue

            valor = float(input("Valor: "))
            print(deposito(conta, valor))

        elif opcao == "3":
            numero = int(input("Número da conta: "))
            conta = banco.buscar_conta(numero)
            if not conta:
                print("Conta não encontrada!")
                continue

            valor = float(input("Valor: "))
            print(sacar(conta, valor))

        elif opcao == "4":
            numero = int(input("Número da conta: "))
            conta = banco.buscar_conta(numero)
            if not conta:
                print("Conta não encontrada!")
                continue

            print(f"Saldo: R$ {conta.ver_saldo():.2f}")

        elif opcao == "0":
            print("Saindo...")
            break

        else:
            print("Opção inválida")