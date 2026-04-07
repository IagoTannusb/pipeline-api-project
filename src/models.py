import datetime
from decimal import Decimal
from sqlalchemy import Column, Integer, Numeric, DateTime, String, func, Identity
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class Base(DeclarativeBase):
    pass

class Candle(Base):
    __tablename__ = 'Candles'

    # Identity(start=1) é a forma mais moderna de garantir auto-incremento
    # Funciona no Oracle 12c+, Postgres 10+ e MySQL (via AUTO_INCREMENT)
    id = Column(Integer, Identity(start=1), primary_key=True)

    symbol = Column(String(20), nullable=False )
    open_time = Column(DateTime, nullable=False)
    close_time = Column(DateTime, nullable=False)
    
    # decimal (valores financeiros)
    open = Column(Numeric(precision=18, scale=8), nullable=False)
    high = Column(Numeric(precision=18, scale=8), nullable=False)
    low = Column(Numeric(precision=18, scale=8), nullable=False)
    close = Column(Numeric(precision=18, scale=8), nullable=False)
    volume = Column(Numeric(precision=24, scale=8), nullable=False)
    
    quote_asset_volume = Column(Numeric(precision=24, scale=8), nullable=False)
    number_of_trades = Column(Integer, nullable=False)
    taker_buy_base_asset_volume = Column(Numeric(precision=24, scale=8), nullable=False)
    
    taker_buy_quote_asset_volume = Column(Numeric(precision=24, scale=8), nullable=False)
    

    created_at = Column(DateTime, default=func.now())