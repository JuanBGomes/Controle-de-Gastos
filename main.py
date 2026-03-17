import Funcoes

while True:
    Funcoes.mostrar_menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        Funcoes.adicionar_gasto()
    elif opcao == "2":
        Funcoes.visualizar()
    elif opcao == "3":
        Funcoes.restante_saldo()
    elif opcao == "4":
        print("Saindo...")
        break
    else:
        print("Opção inválida!")