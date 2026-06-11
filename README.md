# ETL de Vendas com Python, Pandas e SQL Server

## Objetivo

Desenvolver um processo ETL (Extract, Transform and Load) para tratamento, validação e carga de dados de vendas em um banco SQL Server, aplicando regras de qualidade de dados, auditoria e modelagem dimensional.

---

## Tecnologias Utilizadas

* Python 3.8+
* Pandas
* SQLAlchemy
* PyODBC
* SQL Server
* Python Dotenv
* Logging

---

## Arquitetura do Projeto

```text
ETL/
│
├── dados/
│   ├── clientes_sujo.csv
│   ├── produtos_sujo.csv
│   └── vendas_sujo.csv
│
├── transformacao_negocio.py
├── tratamento_dados.py
├── .env
├── etl_vendas.log
│
└── ETL_VENDAS (SQL Server)
```

---

## Fluxo ETL

### 1. Extração

Leitura dos arquivos CSV:

* Clientes
* Produtos
* Vendas

### 2. Transformação

Aplicação das seguintes regras:

* Remoção de registros duplicados
* Validação de datas
* Validação de quantidade
* Validação de desconto
* Validação de clientes existentes
* Validação de produtos existentes
* Tratamento de preços inválidos
* Cálculo de métricas de negócio
* Padronização de estados através de mapeamento de cidades
* Criação de dimensões analíticas

### 3. Carga

Gravação dos dados tratados no SQL Server.

---

## Regras de Qualidade de Dados

As vendas são rejeitadas quando:

* Data da venda inválida
* Quantidade nula ou menor/igual a zero
* Desconto menor que 0%
* Desconto maior que 100%
* Cliente inexistente
* Produto inexistente

Os registros rejeitados são armazenados para auditoria.

---

## Métricas Calculadas

O ETL calcula automaticamente:

### Valor Bruto

```text
Quantidade × Preço Unitário
```

### Valor do Desconto

```text
Valor Bruto × Percentual de Desconto
```

### Valor Líquido

```text
Valor Bruto - Valor do Desconto
```

---

## Modelo de Dados

### Tabela Fato

#### fato_vendas

Contém as métricas de negócio:

* Valor Bruto
* Valor Desconto
* Valor Líquido
* Quantidade

---

### Dimensões

#### dim_clientes

* id_cliente
* nome_cliente
* cidade
* estado

#### dim_produtos

* id_produto
* nome_produto
* preco_unitario

#### dim_data

* data_venda
* ano
* mes
* dia
* nome_mes
* trimestre

---

### Staging

#### stg_clientes

Dados brutos de clientes.

#### stg_produtos

Dados brutos de produtos.

#### stg_vendas

Dados brutos de vendas.

---

### Auditoria

#### log_execucao_etl

Armazena:

* Data da execução
* Quantidade carregada
* Quantidade rejeitada
* Status da execução

---

### Rejeições

#### rejeitados_vendas

Registros rejeitados por regras de negócio.

#### rejeitados_preco

Registros rejeitados por preço inválido.

---

## Configuração

Criar arquivo `.env`

```env
SERVER=localhost\MSSQLSERVER01
DATABASE=ETL_VENDAS
```

---

## Execução

```bash
python transformacao_negocio.py
```

---

## Resultados

Após a execução o processo:

* Carrega dados válidos para o SQL Server
* Registra logs da execução
* Armazena registros rejeitados
* Cria dimensões analíticas
* Mantém histórico de auditoria

---


Projeto desenvolvido para estudo e demonstração de habilidades em:

* ETL
* Python
* Pandas
* SQL Server
* Modelagem Dimensional
* Qualidade de Dados
* Business Intelligence

## Dashboards Power BI

Após o processamento ETL e carga no SQL Server, os dados foram utilizados para construção de dashboards analíticos no Power BI.

### Dashboard Estratégico de Vendas 2025

Visão geral dos principais indicadores comerciais:

* Faturamento Líquido
* Ticket Médio
* Clientes Ativos
* Quantidade de Vendas
* Evolução Mensal do Faturamento
* Top 10 Estados por Faturamento
* Top 10 Produtos por Faturamento

### Análise de Performance Comercial

Painel focado em análise de desempenho:

* Produto Líder
* Estado Líder
* Segmento Líder
* Participação do Produto Líder
* Ranking dos Top Produtos
* Participação por Segmento
* Treemap dos Estados com Maior Faturamento
* Ranking Comparativo por Estado

### Tendências e Crescimento

Painel voltado para análise temporal:

* Crescimento Mensal
* Crescimento Acumulado
* Melhor Mês
* Pior Mês
* Evolução das Vendas por Mês
* Comparação Mês Atual x Mês Anterior
* Ranking das Cidades com Maior Faturamento

---

## Competências Demonstradas

* ETL com Python e Pandas
* Limpeza e Qualidade de Dados
* SQL Server
* Modelagem Dimensional
* Data Warehouse
* Power BI
* DAX
* Storytelling com Dados
* Business Intelligence
* Git e GitHub

# Dashboards Power BI

## 1. Dashboard Estratégico de Vendas

Visão geral dos principais indicadores comerciais.

![Dashboard Estratégico](imagens/dashboard_estrategico.png)

---

## 2. Análise de Performance Comercial

Painel focado em análise de produtos, estados e segmentos.

![Performance Comercial](imagens/performance_comercial.png)

---

## 3. Tendências e Crescimento

Painel para análise temporal e acompanhamento da evolução das vendas.

![Tendências e Crescimento](imagens/tendencias_crescimento.png)


## Autor

André Pensin