import pandas as pd

clientes = pd.read_csv('dados/clientes_sujo.csv')
produtos = pd.read_csv('dados/produtos_sujo.csv')
vendas = pd.read_csv('dados/vendas_sujo.csv')

vendas['data_venda'] = pd.to_datetime(
    vendas['data_venda'],
    errors='coerce'
)

nulos_clientes = (clientes.isna().sum() / len(clientes)) * 100
nulos_produtos = (produtos.isna().sum() / len(produtos)) * 100
nulos_vendas = (vendas.isna().sum() / len(vendas)) * 100

print("\nCLIENTES (%)")
print(nulos_clientes.round(2))

print("\nPRODUTOS (%)")
print(nulos_produtos.round(2))

print("\nVENDAS (%)")
print(nulos_vendas.round(2))