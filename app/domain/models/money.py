from decimal import Decimal
from pydantic import BaseModel

class Money(BaseModel):
    value: Decimal
    currency: str