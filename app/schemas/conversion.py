from pydantic import BaseModel

class ConversionRequest(BaseModel):
    points_to_convert: float

class ConversionResponse(BaseModel):
    msg: str
    tx_hash: str | None = None
    amount_eth: float | None = None
