import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from .models import Base

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

def get_database_urls():
    """Constrói as URLs de conexão com o banco de dados a partir de variáveis de ambiente."""
    postgres_url = (
        f"postgresql+psycopg2://{os.getenv('POSTGRES_USER')}:{os.getenv('POSTGRES_PASSWORD')}@"
        f"{os.getenv('POSTGRES_HOST', 'localhost')}:{os.getenv('POSTGRES_PORT', '5432')}/{os.getenv('POSTGRES_DB')}"
    )
    
    mysql_url = (
        f"mysql+pymysql://{os.getenv('MYSQL_USER')}:{os.getenv('MYSQL_PASSWORD')}@"
        f"{os.getenv('MYSQL_HOST', 'localhost')}:{os.getenv('MYSQL_PORT', '3306')}/{os.getenv('MYSQL_DB')}"
    )
    
    oracle_url = (
        f"oracle+oracledb://{os.getenv('ORACLE_USER')}:{os.getenv('ORACLE_PASSWORD')}@"
        f"{os.getenv('ORACLE_HOST', 'localhost')}:{os.getenv('ORACLE_PORT', '1521')}/{os.getenv('ORACLE_SERVICE_NAME')}"
    )
    
    return {
        "postgres": postgres_url,
        "mysql": mysql_url,
        "oracle": oracle_url
    }

DATABASE_URLS = get_database_urls()

def setup_database(db_type):
    """Cria tabelas baseadas no schema do modelo para o banco selecionado."""
    url = DATABASE_URLS.get(db_type)
    if not url:
        print(f"Erro: Banco {db_type} não configurado.")
        return
    
    try:
        print(f"Conectando ao {db_type} e criando tabelas...")
        engine = create_engine(url)
        Base.metadata.create_all(engine)
        print(f"Sucesso ao configurar {db_type}!")
    except Exception as e:
        print(f"Erro crítico no {db_type}: {e}")
