import pandas as pd

vendas = pd.read_csv('dados/vendas_sujo.csv')
clientes = pd.read_csv('dados/clientes_sujo.csv')
produtos = pd.read_csv('dados/produtos_sujo.csv')

vendas['data_venda'] = pd.to_datetime(
    vendas['data_venda'],
    errors='coerce'
)

rejeitados_data = vendas[
    vendas['data_venda'].isna()
]

## Base inválida

rejeitados_quantidade = vendas[ vendas['quantidade'] <= 0 ] 
rejeitados_desconto = vendas[ (vendas['desconto'] < 0) 
                             | (vendas['desconto'] > 1) ]

rejeitados = vendas[
    (vendas['data_venda'].isna())
    |
    (vendas['quantidade'].isna())
    |
    (vendas['desconto'].isna())
    |
    (vendas['quantidade'] <= 0)
    |
    (vendas['desconto'] < 0)
    |
    (vendas['desconto'] > 1)
    |
    (~vendas['id_cliente'].isin(clientes['id_cliente']))
    |
    (~vendas['id_produto'].isin(produtos['id_produto']))

]


## Base Válida

vendas_validas = vendas[
    (vendas['data_venda'].notna())
    &
    (vendas['quantidade'].notna())
    &
    (vendas['desconto'].notna())
    &
    (vendas['quantidade'] > 0)
    &
    (vendas['desconto'] >= 0)
    &
    (vendas['desconto'] <= 1)
    &
    (vendas['id_cliente'].isin(clientes['id_cliente']))
    &
    (vendas['id_produto'].isin(produtos['id_produto']))
]

## Rejeitados Produtos e Clientes

rejeitados_cliente = vendas[
    ~vendas['id_cliente'].isin(clientes['id_cliente'])
]

rejeitados_produtos = vendas[
    ~vendas['id_produto'].isin(produtos['id_produto'])
]


## Total Validas e Rejeitadas
total = len(vendas)
total_rejeitados = len(rejeitados)
total_validos = len(vendas_validas)

## Rejeitados Nulos
rejeitados_nulos = vendas[
    vendas['quantidade'].isna()
    |
    vendas['desconto'].isna()
]


print(f"Total: {total}")
print(f"Total Rejeitados: {total_rejeitados}")
print(f"Total Válidos: {total_validos}")
print(f"% Rejeitado: {(total_rejeitados / total) * 100:.2f}%")
print(f"Rejeitados por nulos: {len(rejeitados_nulos)}")
print(f"Rejeitados por quantidade: {len(rejeitados_quantidade)}")
print(f"Rejeitados por desconto: {len(rejeitados_desconto)}")
print(f"Rejeitados por data: {len(rejeitados_data)}")
print(f"Rejeitados por cliente inexistente: {len(rejeitados_cliente)}")
print(f"Rejeitados por produto inexistente: {len(rejeitados_produtos)}")