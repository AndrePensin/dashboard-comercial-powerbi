import pandas as pd

clientes = pd.read_csv('dados/clientes_sujo.csv')
produtos = pd.read_csv('dados/produtos_sujo.csv')
vendas = pd.read_csv('dados/vendas_sujo.csv')

vendas['data_venda'] = pd.to_datetime(
    vendas['data_venda'],
    errors='coerce'
)


duplicados_clientes = clientes.duplicated(
    subset=['id_cliente']
).sum()

duplicados_produtos = produtos.duplicated(
    subset=['id_produto']
).sum()

duplicados_vendas = vendas.duplicated(
    subset=['id_venda']
).sum()


clientes = clientes.drop_duplicates(
    subset=['id_cliente'],
    keep='first'
)

produtos = produtos.drop_duplicates(
    subset=['id_produto'],
    keep='first'
)

vendas = vendas.drop_duplicates(
    subset=['id_venda'],
    keep='first'
)

print("\nApos limpeza:")

print(
    clientes.duplicated(subset=['id_cliente']).sum()
)

print(
    produtos.duplicated(subset=['id_produto']).sum()
)

print(
    vendas.duplicated(subset=['id_venda']).sum()
)