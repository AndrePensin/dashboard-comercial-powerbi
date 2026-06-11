import pandas as pd

vendas = pd.read_csv('dados/vendas_sujo.csv')

vendas['data_venda'] = pd.to_datetime(
    vendas['data_venda'],
    errors='coerce'
)

vendas_validas = vendas.dropna(
    subset=['data_venda']
)

vendas_invalidas = vendas[
    vendas['data_venda'].isna()
]


total = len(vendas)

validas = len(vendas_validas)

invalidas = len(vendas_invalidas)

print(f"Total: {total}")
print(f"Válidas: {validas}")
print(f"Inválidas: {invalidas}")
print(f"% Inválidas: {(invalidas / total) * 100:.2f}%")