import streamlit as st
import sqlite3
import pandas as pd
import os

# Caminho para o banco que você acabou de criar
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "database", "tech_jobs.db")

def load_data():
    conn = sqlite3.connect(DB_PATH)
    query = "SELECT * FROM salaries"
    df = pd.read_sql(query, conn)
    conn.close()
    return df

# --- CONFIGURAÇÃO DA PÁGINA ---
st.set_page_config(page_title="Tech Job Insights", layout="wide")
st.title(" Tech Job Salary Dashboard")
st.markdown("Análise de salários baseada no banco de dados SQL processado.")

# Carregar dados
df = load_data()

# --- FILTROS ---
st.sidebar.header("Filtros")
cargos = st.sidebar.multiselect("Selecione os Cargos:", options=df['job_title'].unique(), default=df['job_title'].unique())

df_filtered = df[df['job_title'].isin(cargos)]

# --- GRÁFICOS ---
col1, col2 = st.columns(2)

with col1:
    st.subheader("Média Salarial Mensal (USD)")
    avg_salary = df_filtered.groupby('job_title')['monthly_salary_usd'].mean().sort_values()
    st.bar_chart(avg_salary)

with col2:
    st.subheader("Distribuição por Nível de Experiência")
    exp_dist = df_filtered['experience_level'].value_counts()
    st.write(exp_dist) # Tabela rápida

st.divider()
st.subheader("Dados Brutos do SQL")
st.dataframe(df_filtered)