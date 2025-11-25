# Atividade Prática — SQL + Python + Análise + Streamlit

O projeto implementa uma análise completa de vendas utilizando SQLite, Python/Pandas e um dashboard interativo em Streamlit.
Ele realiza consultas SQL com junções, tratamento de dados e cálculo de métricas importantes como faturamento, produtos mais vendidos e desempenho por categoria.

## Como rodar

#### 🔧 1. Criar ambiente virtual

Windows
````
python -m venv venv
venv\Scripts\activate
````

Linux / macOS
````
python3 -m venv venv
source venv/bin/activate
````

#### 📦 2. Instalar dependências

````
pip install -r requirements.txt
````

#### ▶️ 3. Rodar o dashboard

````
streamlit run src/app.py
````

## Estrutura

````
educ-atividade-sql/
│
├── src/
│   ├── data/
│   │   ├── database.db
│   │   └── scripts_atividade.sql
│   │
│   ├── app.py
│   └── main.py
│
├── venv/
│
├── app.py
│── .gitignore
├── requirements.txt
└── README.md
````

## Autor
Daiana de Paula
