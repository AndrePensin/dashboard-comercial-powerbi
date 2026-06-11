import pandas as pd

from datetime import datetime

from sqlalchemy import create_engine

from urllib.parse import quote_plus

from tratamento_dados import validar_vendas

from config import SERVER, DATABASE

import logging
arquivo_log = logging.FileHandler(
'logs/etl_vendas.log',
encoding='utf-8'
)

formatter = logging.Formatter(
'%(asctime)s | %(levelname)s | %(message)s',
datefmt='%d/%m/%Y %H:%M:%S'
)

arquivo_log.setFormatter(formatter)

logging.basicConfig(
    level=logging.INFO,
    handlers=[arquivo_log]
    )

try:

    logging.info('Início do processo ETL')


    clientes = pd.read_csv('dados/entrada/clientes_sujo.csv')
    produtos = pd.read_csv('dados/entrada/produtos_sujo.csv')
    vendas = pd.read_csv('dados/entrada/vendas_sujo.csv')

    logging.info(f"Clientes lidos: {len(clientes)}")
    logging.info(f"Produtos lidos: {len(produtos)}")
    logging.info(f"Vendas lidas: {len(vendas)}")

    ## Excluir Duplicados Mantendo apenas o Primeiro
    clientes = clientes.drop_duplicates(subset=['id_cliente'], keep='first')
    produtos = produtos.drop_duplicates(subset=['id_produto'], keep='first')
    vendas = vendas.drop_duplicates(subset=['id_venda'], keep='first')


    vendas_validas, rejeitados = validar_vendas(
    vendas,
    clientes,
    produtos
    )


    df = vendas_validas.merge(
    clientes,
    on='id_cliente',
    how='inner'
    )

    df = df.merge(
    produtos,
    on='id_produto',
    how='inner'
    )

    logging.info(f"Registros após merge: {len(df)}")

## Preços Unitarios Null

    rejeitados_preco = df[
    df['preco_unitario'].isna()
    |
    (df['preco_unitario'] <= 0)
    ]

    df = df[
    df['preco_unitario'].notna()
    &
    (df['preco_unitario'] > 0)
    ].copy()


    logging.info(f"Preços rejeitados: {len(rejeitados_preco)}")

    ## Verificar motivos dos Rejeitados

    rejeitados = rejeitados.copy()

    rejeitados['motivo_rejeicao'] = ''

    rejeitados.loc[
        rejeitados['data_venda'].isna(),
        'motivo_rejeicao'
    ]+= 'Data inválida; '

    rejeitados.loc[
        rejeitados['quantidade'].isna()
        |
        (rejeitados['quantidade'] <= 0),
        'motivo_rejeicao'
    ]+= 'Quantidade Inválida; '

    rejeitados.loc[
        rejeitados['desconto'].isna()
        |
        (rejeitados['desconto'] < 0)
        |
        (rejeitados['desconto'] > 1),
        'motivo_rejeicao'
    ]+= 'Desconto Inválido; '

    rejeitados.loc[
       ~rejeitados['id_cliente'].isin(clientes['id_cliente']),
        'motivo_rejeicao'
    ]+= 'Cliente Inexistente; '

    rejeitados.loc[
        ~rejeitados['id_produto'].isin(produtos['id_produto']),
        'motivo_rejeicao'
    ]+= 'Produto Inexistente; '

    rejeitados = rejeitados[
    rejeitados['motivo_rejeicao'] != ''
    ].copy()
     
    rejeitados_preco = rejeitados_preco.copy()
    rejeitados_preco['motivo_rejeicao'] = 'Preço nulo ou menor/igual a zero' 

    rejeitados.to_csv('dados/saida/rejeitados_vendas.csv', index=False, encoding='utf-8')
    rejeitados_preco.to_csv('dados/saida/rejeitados_preco.csv', index=False, encoding='utf-8')



## Vendas

    df['valor_bruto'] = df['quantidade'] * df['preco_unitario']

    df['valor_desconto'] = df['valor_bruto'] * df['desconto']

    df['valor_liquido'] = df['valor_bruto'] - df['valor_desconto']

# Cidades/Estado

    mapa_cidade_estado = {
        'Anapolis': 'GO',
        'Belo Horizonte': 'MG',
        'Rio de Janeiro': 'RJ',
        'Curitiba': 'PR',
        'Petropolis': 'RJ',
        'Serra': 'ES',
        'Maringa': 'PR',
        'Goiania': 'GO',
        'Londrina': 'PR',
        'Campinas': 'SP',
        'Joinville': 'SC',
        'Niteroi': 'RJ',
        'Sorocaba': 'SP',
        'Salvador': 'BA',
        'Porto Alegre': 'RS',
        'Olinda': 'PE',
        'Pelotas': 'RS',
        'Vitoria': 'ES',
        'Uberlandia': 'MG',
        'Florianopolis': 'SC',
        'Santos': 'SP',
        'Feira de Santana': 'BA',
        'Contagem': 'MG',
        'Recife': 'PE',
        'Caxias do Sul': 'RS',
        'Sao Paulo': 'SP',
        'Blumenau': 'SC'

    }

    df['estado_calculado'] = df['cidade'].map(mapa_cidade_estado)
    df['estado'] = df['estado'].fillna(df['estado_calculado'])
    df = df.drop(columns=['estado_calculado'])

    cidades_sem_estado = df[
    df['estado'].isna()
    ]['cidade'].drop_duplicates()

    logging.info(
    f"Cidades com venda: {sorted(df['cidade'].dropna().unique())}"
    )
    logging.info(f"Cidades sem estado mapeado: {len(cidades_sem_estado)}")
    logging.info(f"Estados nulos após mapeamento: {df['estado'].isna().sum()}")


## Formatação dos Campos

    df['quantidade'] = df['quantidade'].astype(int)
    df['ano'] = df['data_venda'].dt.year
    df['mes'] = df['data_venda'].dt.month
    df['dia'] = df['data_venda'].dt.day


## Dimensão Cliente
    dim_cliente = df[[
        'id_cliente',
        'nome_cliente',
        'cidade',
        'estado',
    ]].drop_duplicates().copy()

## Dimensão Produto
    dim_produto = df[[
        'id_produto',
        'nome_produto',
        'preco_unitario'
    ]].drop_duplicates().copy()

 ## Dimensão Data
    dim_data = df[[
        'data_venda',
        'ano',
        'mes',
        'dia'
    ]].drop_duplicates().copy()  

    mapa_meses = {
        1: 'Janeiro',
        2: 'Fevereiro',
        3: 'Março',
        4: 'Abril',
        5: 'Maio',
        6: 'Junho',
        7: 'Julho',
        8: 'Agosto',
        9: 'Setembro',
        10: 'Outubro',
        11: 'Novembro',
        12: 'Dezembro'
    }

    dim_data['nome_mes'] = dim_data['mes'].map(mapa_meses)

    dim_data['trimestre'] = dim_data['data_venda'].dt.quarter

   ## Calendadario de datas

    calendario = pd.DataFrame({
        'data_venda': pd.date_range(
            start='2025-01-01',
            end='2025-12-31',
            freq='D'
        )
    })
    
    calendario['ano'] = calendario['data_venda'].dt.year
    calendario['mes'] = calendario['data_venda'].dt.month
    calendario['dia'] = calendario['data_venda'].dt.day

    calendario['nome_mes'] = calendario['data_venda'].dt.month_name(locale='pt_BR')
    calendario['trimestre'] = calendario['data_venda'].dt.quarter

   ## Tabela de Logs
    
    log_execucao = pd.DataFrame([{
     'data_execucao': datetime.now(),
      'tabela_destino': 'fato_vendas',
      'registros_carregados': len(df),
      'rejeitados_vendas': len(rejeitados),
      'rejeicoes_precos': len(rejeitados_preco),
      'status': 'SUCESSO',
      'mensagem': 'Carga realizada com sucesso'  
    }])



    ## Conexão com o Banco de Dados

    params = quote_plus(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    f"SERVER={SERVER};"
    f"DATABASE={DATABASE};"
    "Trusted_Connection=yes;"
    )

    engine = create_engine(
    f"mssql+pyodbc:///?odbc_connect={params}"
    )

    with engine.connect() as conn:
        logging.info(
        f"Conectado com sucesso ao banco {DATABASE}"
    )

    df.to_sql(
    'fato_vendas',
    con=engine,
    if_exists='replace',
    index=False
    )

    rejeitados.to_sql(
        'rejeitados_vendas',
        con=engine,
        if_exists='replace',
        index=False
    )


    rejeitados_preco.to_sql(
        'rejeitados_preco',
        con=engine,
        if_exists='replace',
        index=False

    )

    dim_cliente.to_sql(
        'dim_clientes',
        con=engine,
        if_exists='replace',
        index=False
    )

    dim_produto.to_sql(
        'dim_produtos',
        con=engine,
        if_exists='replace',
        index=False

    )

    dim_data.to_sql(
        'dim_data',
        con=engine,
        if_exists='replace',
        index=False
    )

    log_execucao.to_sql(
        'log_execucao_etl',
        con=engine,
        if_exists='append',
        index=False
    )

    clientes.to_sql(
        'stg_clientes',
         con=engine,
         if_exists='replace',
         index=False)
    
    produtos.to_sql(
        'stg_produtos',
         con=engine, 
         if_exists='replace', 
         index=False)
    
    vendas.to_sql(
        'stg_vendas', 
        con=engine, 
        if_exists='replace', 
        index=False)
    
    calendario.to_sql(
        'dim_data',
        con=engine,
        if_exists='replace',
        index=False
    )


    logging.info(
    f"Carga SQL Server realizada com sucesso. "
    f"Registros carregados: {len(df)}"
    )
    
    logging.info("Fim do processo ETL")
    

except Exception as erro:

    logging.error(
        f"Erro no processo ETL: {erro}"
    )


    raise
   
    