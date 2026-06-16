fila = []

atendidos = 0

while True:
    print("\n===== RESTAURANTE =====")
    print("1 - Adicionar cliente")
    print("2 - Chamar próximo cliente")
    print("3 - Desistência")
    print("4 - Mostrar fila")
    print("5 - Fechar restaurante")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Digite o nome do cliente: ").strip()

        if nome == "":
            print("Nome inválido.")

        elif nome in fila:
            print("Esse cliente já está na fila.")

        else:
            fila.append(nome)
            print(nome, "foi adicionado à fila.")

    elif opcao == "2":
        if len(fila) == 0:
            print("Não há ninguém esperando.")
        else:
            cliente = fila.pop(0)
            atendidos += 1
            print("Chamando:", cliente)

    elif opcao == "3":
        nome = input("Digite o nome do cliente: ").strip()

        if nome in fila:
            fila.remove(nome)
            print(nome, "foi removido da fila.")
        else:
            print("Cliente não encontrado.")

    elif opcao == "4":
        if len(fila) == 0:
            print("Não há ninguém na espera.")
        else:
            print("\nFila de espera:")
            for posicao, cliente in enumerate(fila, start=1):
                print(posicao, "-", cliente)

    elif opcao == "5":
        print("\n===== RESTAURANTE FECHADO =====")

        print("Clientes restantes na fila:", len(fila))

        if len(fila) > 0:
            print("Clientes sem atendimento:")
            for cliente in fila:
                print("-", cliente)
        else:
            print("Nenhum cliente ficou sem atendimento.")

        print("Total de clientes atendidos:", atendidos)

        break

    else:
        print("Opção inválida. Tente novamente.")