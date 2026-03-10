import sqlite3
import pandas as pd
import os

# Caminhos
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "database", "tech_jobs.db")
PROCESSED_PATH = os.path.join(BASE_DIR, "data", "processed", "salaries_cleaned.csv")

def load_data_to_sql():
    print("🗄️ Iniciando o carregamento no SQL...")

    if not os.path.exists(PROCESSED_PATH):
        print("❌ Erro: Arquivo processado não encontrado!")
        return

    # 1. Conectar ao Banco de Dados (ele cria o arquivo .db se não existir)
    conn = sqlite3.connect(DB_PATH)

    try:
        # 2. Ler o CSV limpo
        df = pd.read_csv(PROCESSED_PATH)

        # 3. Salvar no SQL (Tabela chamada 'salaries')
        # Se a tabela já existir, ele substitui (if_exists='replace')
        df.to_sql('salaries', conn, if_exists='replace', index=False)

        print("-" * 40)
        print("✅ SUCESSO! Dados carregados no SQLite.")
        print(f"📍 Banco criado em: {DB_PATH}")

        # 4. Teste rápido: Fazer uma query SQL de verdade
        query = "SELECT job_title, AVG(monthly_salary_usd) FROM salaries GROUP BY job_title"
        res = pd.read_sql(query, conn)
        print("\n📊 Média salarial por cargo (Direto do SQL):")
        print(res)
        print("-" * 40)

    except Exception as e:
        print(f"❌ Erro no SQL: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    load_data_to_sql()