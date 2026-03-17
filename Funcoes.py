import os
from Dados import gastos, salario


def mostrar_menu():
    print("\n--- Menu de Gastos ---")
    print("1 - Adicionar Gasto")
    print("2 - Visualizar")
    print('3 - Restante de saldo')
    print("4 - Sair")

def adicionar_gasto():
   try:
    nome_gasto = input('Insira o nome do gasto: ')
    valor_gasto = float(input('Insira o valor: '))
    gastos[nome_gasto] = valor_gasto
    input('pressione enter para continuar:')
    os.system('CLS')

   except ValueError:
    print('Por favor digite somente números')
   

def visualizar():
    if not gastos:
        print('Nenhum valor adicionado')
    else:
        for chave, valor in gastos.items():
            print(f'{chave:<15}  R$ {valor:.2f}')
                
        input('Pressione enter para continuar:')
        os.system('CLS')

def restante_saldo():
    total = sum(gastos.values())
    print(f'Seus gastos foram de {total}, sobrando {salario - total} ')
    input('Pressione enter para continuar')
    os.system('CLS')


while True:
    mostrar_menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        adicionar_gasto()
    elif opcao == "2":
        visualizar()
    elif opcao == "3":
        restante_saldo()
    elif opcao == "4":
        print("Saindo...")
        break
    else:
        print("Opção inválida!")