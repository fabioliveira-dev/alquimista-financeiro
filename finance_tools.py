# Importando ferramenta para leitura dos dados.
import pandas as pd
import matplotlib.pyplot as plt
import json

# Carrega os dados de um arquivo JSON.
def carregar_dados(caminho_do_arquivo):
    try:
        # Abre o arquivo, carrega e retorna os dados.
        with open(caminho_do_arquivo, 'r', encoding='utf-8') as arquivo:
            return json.load(arquivo)
    # Caso o arquivo ainda não exista, retorna uma lista vazia.
    except FileNotFoundError:
        return []

# Salva os dados em um arquivo JSON.
def salvar_dados(caminho_arquivo, dados):
    # Abrimos o arquivo com o encoding, como já estava. Perfeito.
    with open(caminho_arquivo, 'w', encoding='utf-8') as arquivo:
        # Usamos o feitiço json.dump() (sem o 's').
        # Ele é o especialista em salvar diretamente em arquivos.
        # Entregamos a ele os dados e o "carteiro" (a variável 'arquivo').
        json.dump(dados, arquivo, indent=4, ensure_ascii=False) 

# Registrar as Despesas:
def registrar_despesa():
    # Criamos um dicionário para a nova despesa.
    nova_despesa = {}
    categoria = input("Qual a categoria? (ex: Alimentação): ")
    descricao = input("Qual a descrição da despesa? (ex: Almoço): ")
    valor = float(input("Qual o valor gasto? (ex: 25.50): "))
    # Preenchemos o dicionário com os dados da despesa.
    nova_despesa['categoria'] = categoria
    nova_despesa['descricao'] = descricao
    nova_despesa['valor'] = valor
    print('Despesa registrada com sucesso!\n')
    # Retornamos o dicionário da nova despesa.
    return nova_despesa

def analisar_despesas(lista_despesas):
    # Verifica se a lista de despesas está vazia.
    if not lista_despesas:
        print("Nenhuma despesa registrada para análise.")
        return
    # Tranformando a lista no DataFrame do Pandas.
    df_despesas = pd.DataFrame(lista_despesas)
    # Agrupa as despesas por categoria e soma os valores.
    despesas_categoria = df_despesas.groupby('categoria')['valor'].sum()
    return despesas_categoria

# Visualizar os Gastos no grafico de barras:
def visualizar_gastos(dados_analisados):
    # Verifica se os dados analisados estão vazios.
    if dados_analisados.empty:
        print("Nenhum dado para visualizar.")
        return
    # Cria um gráfico de barras com os dados analisados.
    eixo_x = dados_analisados.index # Eixo X: categorias
    eixo_y = dados_analisados.values # Eixo Y: valores totais
    plt.bar(eixo_x, eixo_y)
    plt.title('Total de Gastos por Categoria') # Título do gráfico
    plt.xlabel('Categoria') # Renomeando o eixo X para "Categoria"
    plt.ylabel('Valor Gasto (R$)') # Renomeindo o eixo Y para "Valor Gasto (R$)"
    plt.xticks(rotation=45, ha='right') # Rotaciona os rótulos do eixo x para melhor legibilidade
    plt.tight_layout()  # Ajusta o layout para evitar sobreposição de texto
    plt.show()  # Exibe o gráfico
    print("Gráfico de gastos por categoria exibido com sucesso!\n")
    