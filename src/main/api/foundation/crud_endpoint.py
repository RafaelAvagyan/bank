from typing import Protocol, Optional
from src.main.api.models.base_model import BaseModel
from requests import Response

# Протокол менее жесткий чем абстракция
# Протокол описывает интерфейс для проверки типов без необходимости наслдеования

class CrudEndpoint(Protocol):
    def post(self, model: Optional[BaseModel]) -> BaseModel | Response:...
    def get(self, user_id: int) -> BaseModel | Response:...
    def delete(self, user_id: int) -> BaseModel | Response:...
