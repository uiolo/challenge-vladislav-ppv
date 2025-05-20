from pydantic import BaseModel

class BetRequest(BaseModel):
    id: int
    amount: int
    currency: str
    game: str
    player: str
    token: str

class WinRequest(BaseModel):
    id: int
    amount: int
    currency: str
    game: str
    player: str
    token: str

class RefundRequest(BaseModel):
    id: int
    amount: int
    currency: str
    game: str
    player: str
    token: str