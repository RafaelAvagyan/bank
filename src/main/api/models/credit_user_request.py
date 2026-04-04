from src.main.api.models.base_model import BaseModel

class CreditUserRequest(BaseModel):
    accountId: int
    amount: int
    termMonths: int