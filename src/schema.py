from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from decimal import Decimal

class CandleSchema(BaseModel):
    
    symbol: str
    # datetime
    open_time: datetime
    close_time: datetime
    
    # decimal (valores financeiros)
    open: Decimal
    high: Decimal
    low: Decimal
    close: Decimal
    volume: Decimal
    
    quote_asset_volume: Decimal
    number_of_trades: int = Field(ge=0)
    taker_buy_base_asset_volume: Decimal
    taker_buy_quote_asset_volume: Decimal

    model_config = ConfigDict(from_attributes=True)