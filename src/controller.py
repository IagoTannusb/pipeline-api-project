import os
from dotenv import load_dotenv
from typing import List
import requests
from datetime import datetime
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from .database import DATABASE_URLS
from .models import Candle
from .schema import CandleSchema

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

# URL da API da Binance
URL_BINANCE = os.getenv('BINANCE_API_URL', 'https://api.binance.com/api/v3/klines')

def fetch_binance_data(symbol: str, interval: str, limit: int) -> list:
    """Busca dados brutos da API da Binance."""
    params = {
        'symbol': symbol,
        'interval': interval,
        'limit': limit
    }
    try:
        response = requests.get(URL_BINANCE, params=params)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Erro ao buscar dados da API: {e}")
        return []

def process_and_validate_data(raw_data, symbol: str) -> List[CandleSchema]:
    """Transforma os dados brutos e valida com o Pydantic Schema."""
    colunas = [
        'open_time', 'open', 'high', 'low', 'close', 'volume',
        'close_time', 'quote_asset_volume', 'number_of_trades',
        'taker_buy_base_asset_volume', 'taker_buy_quote_asset_volume'
    ]
    
    validated_candles = []
    
    for item in raw_data:
        # Mapeia colunas da API para dicionário
        data_dict = dict(zip(colunas, item[:11]))
        data_dict['symbol'] = symbol
        
        # Conversão de timestamps de ms para datetime
        data_dict['open_time'] = datetime.fromtimestamp(data_dict['open_time'] / 1000)
        data_dict['close_time'] = datetime.fromtimestamp(data_dict['close_time'] / 1000)
        
        try:
            # Validação via Pydantic
            candle_validado = CandleSchema(**data_dict)
            validated_candles.append(candle_validado)
        except Exception as e:
            print(f"Erro de validação para o candle em {data_dict['open_time']}: {e}")
            
    return validated_candles

def save_to_database(validated_data, db_type='postgres') -> None:
    """Salva a lista de objetos validados no banco de dados."""
    url = DATABASE_URLS.get(db_type)
    if not url:
        print(f"Configuração para '{db_type}' não encontrada.")
        return

    engine = create_engine(url)
    Session = sessionmaker(bind=engine)
    
    with Session() as session:
        try:
            for candle_pydantic in validated_data:
                # Converte Pydantic -> Model SQLAlchemy
                new_candle = Candle(**candle_pydantic.model_dump())
                session.add(new_candle)
            
            session.commit()
            print(f"Sucesso: {len(validated_data)} registros salvos no {db_type}.")
        except Exception as e:
            session.rollback()
            print(f"Erro ao salvar no banco de dados: {e}")
