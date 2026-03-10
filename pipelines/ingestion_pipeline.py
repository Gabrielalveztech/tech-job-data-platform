import pandas as pd
import os

# 1. Descobre onde a pasta raiz do projeto está (sobe um nível a partir de 'pipelines')
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 2. Monta o caminho correto para a pasta data na raiz
RAW_DATA_PATH = os.path.join(BASE_DIR, "data", "raw", "salaries_raw.csv")

def check_local_data():
    print(f"🚀 Procurando arquivo em: {RAW_DATA_PATH}")

    if os.path.exists(RAW_DATA_PATH):
        try:
            # Tenta ler o arquivo
            df = pd.read_csv(RAW_DATA_PATH)
            print("-" * 40)
            print(f"✅ SUCESSO! O arquivo foi carregado.")
            print(f"📊 Linhas lidas: {len(df)}")
            print(f"📋 Colunas: {df.columns.tolist()}")
            print("-" * 40)
        except Exception as e:
            print(f"❌ Erro ao ler o conteúdo: {e}")
    else:
        print(f"❌ ERRO: Arquivo não encontrado!")
        print(f"Por favor, verifique se o arquivo está em: {RAW_DATA_PATH}")

if __name__ == "__main__":
    check_local_data()