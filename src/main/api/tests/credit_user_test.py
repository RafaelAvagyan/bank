import requests
import pytest
from sqlalchemy.orm import Session

from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_user_request import CreditUserRequest
from src.main.api.models.login_user_request import LoginUserRequest





class TestCreditUser:
    def test_credit_user(self, db_session: Session, api_manager, user_credit):
        credit_user_response = api_manager.user_steps.credit(
            username=user_credit.create_user_request.username,
            password=user_credit.create_user_request.password,
            credit_request=user_credit.credit_user_request
        )

        assert credit_user_response.amount == user_credit.credit_user_request.amount

        credit_from_db = Account.get_account_by_id(db_session, user_credit.account_response.id)
        assert credit_from_db.balance == user_credit.credit_user_request.amount, "Баланс в БД после кредита некорректный"


# class TestCreditUser:
#     @pytest.mark.parametrize(
#         "create_user_request",
#         [RandomModelGenerator.generate(CreateUserRequest)]
#     )
#     def test_credit_user(self, api_manager, create_user_request):
#         create_user_request = RandomModelGenerator.generate(CreateUserRequest)
#         create_user_request.role = "ROLE_CREDIT_SECRET"
#         response = api_manager.admin_steps.create_user(create_user_request)
#
#         assert create_user_request.username == response.username
#         assert create_user_request.role == response.role
#
#         login_user_request = LoginUserRequest(
#             username=create_user_request.username,
#             password=create_user_request.password
#         )
#         login_response = api_manager.admin_steps.login_user(login_user_request)
#
#         assert login_user_request.username == login_response.user.username
#
#         create_account_response = api_manager.user_steps.create_account(create_user_request)
#
#         assert create_account_response.balance == 0
#         account_id = create_account_response.id
#
#
#         credit_user_request = CreditUserRequest(
#             accountId=account_id,
#             amount=5000,
#             termMonths=12
#         )
#         credit_user_response = api_manager.user_steps.credit(
#             username=create_user_request.username,
#             password=create_user_request.password,
#             credit_request=credit_user_request
#         )
#         assert credit_user_response.amount == 5000