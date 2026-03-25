"""
Dados fictícios de e-commerce e popula o banco SQLite.

"""
import random, sqlite3
from datetime import datetime, timedelta
from pathlib import Path
import pandas as pd
from faker import Faker

fake = Faker("pt_BR")
random.seed(42)
Faker.seed(42)

DB_PATH     = Path(__file__).resolve().parent / "vendas.db"
N_CLIENTES  = 200
N_PEDIDOS   = 800
DATA_INICIO = datetime(2023, 1, 1)
DATA_FIM    = datetime(2024, 12, 31)

PRODUTOS = [
    ("Notebook Gamer",        "Eletrônicos", 4500.00),
    ("Monitor 27\"",          "Eletrônicos", 1200.00),
    ("Teclado Mecânico",      "Eletrônicos",  350.00),
    ("Mouse Sem Fio",         "Eletrônicos",  180.00),
    ("Headset USB",           "Eletrônicos",  250.00),
    ("Cadeira Ergonômica",    "Móveis",      1800.00),
    ("Mesa de Escritório",    "Móveis",       900.00),
    ("Estante de Madeira",    "Móveis",       650.00),
    ("Luminária LED",         "Móveis",       120.00),
    ("Curso Python Online",   "Educação",     299.00),
    ("Curso SQL Avançado",    "Educação",     199.00),
    ("Livro Data Science",    "Educação",      89.00),
    ("Camiseta Algodão",      "Vestuário",     59.00),
    ("Tênis Esportivo",       "Vestuário",    289.00),
    ("Mochila Notebook",      "Vestuário",    159.00),
    ("Garrafa Térmica",       "Utilidades",    79.00),
    ("Agenda 2024",           "Utilidades",    45.00),
    ("Kit Canetas",           "Utilidades",    29.00),
    ("Suporte para Notebook", "Utilidades",   110.00),
    ("Webcam Full HD",        "Eletrônicos",  380.00),
]
ESTADOS = ["SP","RJ","MG","RS","PR","SC","BA","GO","PE","CE"]

def gerar_data():
    delta = DATA_FIM - DATA_INICIO
    return DATA_INICIO + timedelta(days=random.randint(0, delta.days))

clientes = [
    {"id": i, "nome": fake.name(), "cidade": fake.city(),
     "estado": random.choice(ESTADOS), "email": fake.email()}
    for i in range(1, N_CLIENTES + 1)
]
produtos = [
    {"id": i, "nome": n, "categoria": c, "preco": p}
    for i, (n, c, p) in enumerate(PRODUTOS, start=1)
]

pedidos, itens, item_id = [], [], 1
for pedido_id in range(1, N_PEDIDOS + 1):
    pedidos.append({
        "id": pedido_id,
        "cliente_id": random.randint(1, N_CLIENTES),
        "data": gerar_data().strftime("%Y-%m-%d"),
        "status": random.choices(
            ["concluído","cancelado","pendente"], weights=[75,15,10]
        )[0],
    })
    for prod_id in random.sample(range(1, 21), random.randint(1, 4)):
        itens.append({
            "id": item_id, "pedido_id": pedido_id,
            "produto_id": prod_id, "quantidade": random.randint(1, 3),
        })
        item_id += 1

conn = sqlite3.connect(DB_PATH)
pd.DataFrame(clientes).to_sql("clientes", conn, if_exists="replace", index=False)
pd.DataFrame(produtos).to_sql("produtos",  conn, if_exists="replace", index=False)
pd.DataFrame(pedidos).to_sql("pedidos",    conn, if_exists="replace", index=False)
pd.DataFrame(itens).to_sql("itens",        conn, if_exists="replace", index=False)
conn.close()
print(f"✓ {DB_PATH} criado: {len(clientes)} clientes | {len(pedidos)} pedidos | {len(itens)} itens")