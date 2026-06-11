import pandas as pd 
import logging


clientes = pd.read_csv('dados/entrada/clientes_sujo.csv')
produtos = pd.read_csv('dados/entrada/produtos_sujo.csv')
vendas = pd.read_csv('dados/entrada/vendas_sujo.csv')

def validar_vendas(vendas, clientes, produtos):

    logging.info("Ininiciando validação das vendas")

    vendas = vendas.copy()

    vendas['data_venda'] = pd.to_datetime(
        vendas['data_venda'],
        errors='coerce'
    )
    

    condicao_valida = (
        vendas['data_venda'].notna()
        &
        vendas['quantidade'].notna()
        &
        vendas['desconto'].notna()
        &
        (vendas['quantidade'] > 0)
        &
        (vendas['desconto'] >= 0)
        &
        (vendas['desconto'] <= 1)
        &
        vendas['id_cliente'].isin(clientes['id_cliente'])
        &
        vendas['id_produto'].isin(produtos['id_produto'])

    )
    
    vendas_validas = vendas[condicao_valida]
    rejeitados = vendas[~condicao_valida]

    logging.info(f"Registros válidos: {len(vendas_validas)}")
    logging.info(f"Registros rejeitados: {len(rejeitados)}")

    return vendas_validas, rejeitados

