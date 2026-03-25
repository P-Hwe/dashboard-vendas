# Dashboard de Vendas com SQL e Python

Projeto de portfólio para análise de dados de e-commerce, com geração de dados fictícios, consultas SQL e visualizações em notebook.

## Visão geral

Este projeto simula um cenário real de negócio e responde perguntas como:

- Quais produtos mais vendem?
- Como evolui o faturamento mensal?
- Quais métricas podem apoiar decisões comerciais?

## Stack

- Python
- SQLite
- Pandas
- Matplotlib
- Seaborn
- Jupyter Notebook

## Estrutura do projeto

- `data/seed.py` → gera dados e cria o banco
- `data/vendas.db` → base SQLite usada nas análises
- `sql/queries.sql` → consultas SQL
- `sql/schema.sql` → esquema (opcional)
- `notebook.ipynb` → exploração e gráficos

## Como executar

No PowerShell, dentro da pasta do projeto:

1. Criar ambiente virtual
	- `py -m venv .venv`
	- `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`
	- `.\.venv\Scripts\Activate.ps1`

2. Instalar dependências
	- `python -m pip install --upgrade pip`
	- `python -m pip install -r requirements.txt`

3. Gerar base de dados
	- `python data\seed.py`

4. Abrir o notebook
	- `python -m notebook`
	- ou abrir `notebook.ipynb` no VS Code

## Resultados esperados

- Banco `data/vendas.db` criado com tabelas `clientes`, `produtos`, `pedidos` e `itens`
- Gráficos salvos:
  - `top_produtos.png`
  - `faturamento_mensal.png`


## Sobre

Projeto focado em demonstrar habilidades de:

- modelagem simples de dados
- escrita de consultas SQL
- análise exploratória com Python
- comunicação visual de métricas

---

Se este repositório foi útil, deixe uma ⭐.
