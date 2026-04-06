from dataclasses import dataclass

from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_user_request import CreditUserRequest


@dataclass
class UserCreditFixture:
    create_user_request: CreateUserRequest
    account_response: object
    credit_user_request: CreditUserRequest