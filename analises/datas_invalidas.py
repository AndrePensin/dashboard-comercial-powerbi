import pandas as pd

vendas = pd.read_csv('dados/vendas_sujo.csv')

vendas['data_venda'] = pd.to_datetime(
    vendas['data_venda'],
    errors='coerce'
)

datas_invalidas = vendas['data_venda'].isna().sum()

print(f"Datas inválidas: {datas_invalidas}")
