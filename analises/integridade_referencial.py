import pandas as pd

clientes = pd.read_csv('dados/clientes_sujo.csv')
produtos = pd.read_csv('dados/produtos_sujo.csv')
vendas = pd.read_csv('dados/vendas_sujo.csv')

clientes_inexistentes = vendas[
    ~vendas['id_cliente'].isin(clientes['id_cliente'])
]

produtos_inexistentes = vendas[
    ~vendas['id_produto'].isin(produtos['id_produto'])
]

print(f"Vendas com cliente inexistente: {len(clientes_inexistentes)}")
print(f"Vendas com produto inexistente: {len(produtos_inexistentes)}")

print(
    clientes_inexistentes['id_cliente']
    .drop_duplicates()
    .sort_values()
)

print(
    produtos_inexistentes['id_produto']
    .drop_duplicates()
    .sort_values()
)