import pandas as pd

clientes = pd.read_csv('dados/clientes_sujo.csv')
produtos = pd.read_csv('dados/produtos_sujo.csv')
vendas = pd.read_csv('dados/vendas_sujo.csv')

print("Quantidade de linhas:")
print("Clientes:", len(clientes))
print("Produtos:", len(produtos))
print("Vendas:", len(vendas))

print("\nQuantidade de colunas:")
print("Clientes:", len(clientes.columns))
print("Produtos:", len(produtos.columns))
print("Vendas:", len(vendas.columns))

print("\nEstrutura dos dados:")

print("\nCLIENTES")
clientes.info()

print("\nPRODUTOS")
produtos.info()

print("\nVENDAS")
vendas.info()