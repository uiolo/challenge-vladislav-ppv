from pydantic import BaseModel

class BetResponse(BaseModel):
    transactionId: str
    balance: int

class WinResponse(BaseModel):
    transactionId: str
    balance: int

class RefundResponse(BaseModel):
    transactionId: str
    balance: int