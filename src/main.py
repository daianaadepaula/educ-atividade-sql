import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from IPython.display import display

#  Conexão com SQLite
conn = sqlite3.connect("atividade.db")
cursor = conn.cursor()

# Executar o script SQL
with open("./src/data/scripts_atividade.sql", "r", encoding="utf-8") as f:
    cursor.executescript(f.read())

# Consulta combinada
query = """
SELECT
    v.id_venda,
    v.data_venda,
    p.nome_produto,
    p.categoria,
    p.preco_unitario,
    v.quantidade,
    v.desconto,
    (p.preco_unitario * IFNULL(v.quantidade,0)) - IFNULL(v.desconto,0) AS valor_total
FROM vendas v
LEFT JOIN produtos p
ON v.id_produto = p.id_produto;
"""

df = pd.read_sql_query(query, conn)

print("Preview:")
display(df.head())

print("\nValores nulos por coluna:")
print(df.isna().sum())
