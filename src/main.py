import os
from dotenv import load_dotenv
from .controller import fetch_binance_data, process_and_validate_data, save_to_database
from .database import setup_database

# Carrega as variáveis de ambiente
load_dotenv()

def run_pipeline(symbol: str = 'BTCUSDT', interval: str = '1h', limit: int = 50, db_types: list = ['postgres']):
    """Orquestra o fluxo: Coleta -> Validação -> Carga"""
    print(f"--- Iniciando Pipeline para {symbol} ({interval}) ---")
    
    # 1. Coleta (API)
    raw_data = fetch_binance_data(symbol, interval, limit)
    if not raw_data:
        print("Finalizando: Nenhum dado coletado.")
        return
    
    # 2. Validação (Schema/Pydantic)
    validated_data = process_and_validate_data(raw_data, symbol)
    if not validated_data:
        print("Finalizando: Nenhum dado passou na validação.")
        return
    
    # 3. Carga (Banco de Dados) -> iterar sobre os bancos solicitados
    for db in db_types:
        print(f"Configurando e enviando dados para o banco: {db}")
        setup_database(db) # Garante que a tabela existe
        save_to_database(validated_data, db)
    
    print("--- Pipeline Finalizado com Sucesso ---")

if __name__ == "__main__":
    # Configure aqui a lista de bancos que deseja usar (postgres, mysql, ou oracle)
    bancos_alvo = ["postgres", "mysql", "oracle"]
    run_pipeline(symbol='BTCUSDT', db_types=bancos_alvo)
