import sqlite3
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

# Função: Executar script SQL
def init_db():
    conn = sqlite3.connect("./src/data/database.db")
    cursor = conn.cursor()

    with open("./src/data/scripts_atividade.sql", "r", encoding="utf-8") as f:
        sql_script = f.read()

    cursor.executescript(sql_script)
    conn.commit()
    conn.close()


# Função: Buscar dados com JOIN + cálculo
def load_data():
    conn = sqlite3.connect("./src/data/database.db")

    query = """
    SELECT
        v.id_venda,
        v.id_produto,
        p.nome_produto,
        p.categoria,
        p.preco_unitario,
        v.quantidade,
        v.data_venda,
        v.desconto,
        (p.preco_unitario * COALESCE(v.quantidade, 0) - COALESCE(v.desconto, 0)) AS valor_total
    FROM vendas v
    LEFT JOIN produtos p ON v.id_produto = p.id_produto
    """

    df = pd.read_sql_query(query, conn)
    conn.close()
    return df


# Tratamento de valores nulos
def limpar_dados(df):
    df_limpo = df.copy()

    # Preencher NAs
    df_limpo["categoria"] = df_limpo["categoria"].fillna("Sem categoria")
    df_limpo["preco_unitario"] = df_limpo["preco_unitario"].fillna(0)
    df_limpo["quantidade"] = df_limpo["quantidade"].fillna(0)
    df_limpo["desconto"] = df_limpo["desconto"].fillna(0)

    # Recalcular valor_total
    df_limpo["valor_total"] = (
        df_limpo["preco_unitario"] * df_limpo["quantidade"] - df_limpo["desconto"]
    )

    return df_limpo


# STREAMLIT
st.title("📊 Análise de Vendas com SQLite + Python + Streamlit")

if st.button("Criar/Resetar Banco de Dados"):
    init_db()
    st.success("Banco SQLite criado com sucesso!")

st.subheader("📥 Carregar Dados")
df = load_data()
st.dataframe(df)

# Dados tratados
st.subheader("🧹 Tratamento de Dados (Nulos)")
df_limpo = limpar_dados(df)
st.dataframe(df_limpo)

# Métricas e Indicadores
st.subheader("📈 Indicadores de Vendas")

total_quantidade = df_limpo["quantidade"].sum()
total_faturamento = df_limpo["valor_total"].sum()
media_categoria = df_limpo.groupby("categoria")["valor_total"].mean()
produtos_top = df_limpo.groupby("nome_produto")["quantidade"].sum().sort_values(ascending=False)

st.metric("Total vendido (itens)", total_quantidade)
st.metric("Faturamento total (R$)", round(total_faturamento, 2))

st.write("### Média de faturamento por categoria")
st.dataframe(media_categoria)

st.write("### Produtos mais vendidos")
st.dataframe(produtos_top)

# Gráficos
st.subheader("📊 Gráfico: Faturamento por categoria")
fig1, ax1 = plt.subplots()
media_categoria.plot(kind="bar", ax=ax1)
st.pyplot(fig1)

st.subheader("📈 Gráfico: Faturamento por dia")
df_por_dia = df_limpo.groupby("data_venda")["valor_total"].sum()

fig2, ax2 = plt.subplots()
df_por_dia.plot(kind="line", marker="o", ax=ax2)
st.pyplot(fig2)

# Conclusões
st.subheader("📌 Conclusões")
st.write("""
- Categorias com maior faturamento aparecem no gráfico de barras.
- Dias com maior volume de vendas aparecem no gráfico de linha.
- A existência de descontos e valores nulos influencia diretamente o valor total.
- O tratamento de nulos foi essencial para evitar erros na análise.
""")
