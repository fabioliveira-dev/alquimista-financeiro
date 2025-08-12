# Importando o modulo com as funções e as bibliotecas necessarias.
import finance_tools
import json
import pandas as pd

# Importando os dados para uma variavel.
arquivo_de_dados = 'despesas.json'

# Salvar os dados em um arquivo JSON.
finance_tools.salvar_dados('despesas,json', arquivo_de_dados)

# Carregar os dados do arquivo JSON.
lista_despesas = finance_tools.carregar_dados('despesas.json')

print('--- Programa Alquimista Financeiro ---\n')
while True:
    try:
        print(" Menu: ")
        print('\n1. Registrar Despesa.\n2. Listar Despesas.\n3. Sair.\n')
        opcao = int(input("Escolha uma opção: "))
        if opcao == 1:
            # Chama a função para registrar uma nova despesa.
            nova_despesa = finance_tools.registrar_despesa()
            # Adiciona a nova despesa à lista de despesas.
            lista_despesas.append(nova_despesa)
            # Salva as despesas atualizadas no arquivo JSON.
            finance_tools.salvar_dados(arquivo_de_dados, lista_despesas)
        elif opcao == 2:
            listar_despesas = finance_tools.analisar_despesas(lista_despesas)
            print('\n','-'*50, '\n')
            finance_tools.visualizar_gastos(listar_despesas)
            print('-'*50, '\n')
        elif opcao == 3:
            print('-'*50)
            print("\n    Saindo do programa. Até logo!    \n")
            print('-'*50)
            # Encerra o Laço infinito.
            break
        else:
            print("Opção inválida. Por favor, escolha uma opção válida.")
    except ValueError:
        print("Opção inválida. Por favor, escolha a opção correta.")
