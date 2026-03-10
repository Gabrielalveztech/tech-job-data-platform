import pandas as pd
import os

# Caminhos automáticos
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_PATH = os.path.join(BASE_DIR, "data", "raw", "salaries_raw.csv")
PROCESSED_PATH = os.path.join(BASE_DIR, "data", "processed", "salaries_cleaned.csv")

def run_processing():
    print("🧹 Iniciando a limpeza dos dados...")

    if not os.path.exists(RAW_PATH):
        print("❌ Erro: O arquivo bruto (raw) não foi encontrado!")
        return

    # 1. Carregar os dados
    df = pd.read_csv(RAW_PATH)

    # 2. Limpeza: Remover espaços extras nos nomes das colunas
    df.columns = [col.strip() for col in df.columns]

    # 3. Transformação: Criar coluna de Salário Mensal (Salary / 12)
    df['monthly_salary_usd'] = (df['salary_in_usd'] / 12).round(2)

    # 4. Padronização: Deixar os cargos (job_title) em letras maiúsculas
    df['job_title'] = df['job_title'].str.upper()

    # 5. Garantir que a pasta 'processed' existe
    os.makedirs(os.path.dirname(PROCESSED_PATH), exist_ok=True)

    # 6. Salvar o arquivo limpo
    df.to_csv(PROCESSED_PATH, index=False)

    print("-" * 40)
    print("✨ DADOS PROCESSADOS COM SUCESSO!")
    print(f"📍 Salvo em: {PROCESSED_PATH}")
    print(f"📊 Colunas finais: {df.columns.tolist()}")
    print(f"💰 Exemplo de salário mensal: ${df['monthly_salary_usd'].iloc[0]}")
    print("-" * 40)

if __name__ == "__main__":
    run_processing()