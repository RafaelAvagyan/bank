from src.main.api.models.base_model import BaseModel

class CreditUserResponse(BaseModel):
    id: int
    amount: int
    termMonths: int
    balance: int
    creditId: int