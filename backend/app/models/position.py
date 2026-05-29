from pydantic import BaseModel
from typing import Optional

class SwingPosition(BaseModel):
    symbol: str
    entry_price: float
    current_price: float
    shares: int

class PutCreditSpread(BaseModel):
    symbol: str
    short_put: float
    long_put: float
    expiration: str
    credit_received: float
    max_risk: float
    delta: Optional[float] = None
    theta: Optional[float] = None
