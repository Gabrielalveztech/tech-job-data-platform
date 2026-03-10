import os
import subprocess

def run_step(script_path):
    print(f"\n Executando: {os.path.basename(script_path)}...")
    result = subprocess.run(["python", script_path], capture_output=True, text=True)
    if result.returncode == 0:
        print(result.stdout)
    else:
        print(f" Erro ao rodar {script_path}:")
        print(result.stderr)

def main():
    print("INICIANDO PLATAFORMA DE DADOS TECH-JOB ")

    # Lista de passos na ordem correta
    steps = [
        "pipelines/ingestion_pipeline.py",
        "pipelines/processing_pipeline.py",
        "database/db_connection.py"
    ]

    for step in steps:
        run_step(step)

    print("\n Todos os processos de dados concluídos!")
    print(" Para abrir o Dashboard, use: streamlit run api/dashboard.py")

if __name__ == "__main__":
    main()