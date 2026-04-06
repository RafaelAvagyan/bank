from src.main.api.classes.api_manager import ApiManager
from sqlalchemy.orm import Session

from src.main.api.db.crud.account_crud import AccountCrudDb as Account
from src.main.api.models.deposit_request import DepositRequest
import pytest


class TestDeposit:
    def test_deposit_user(self, db_session: Session, api_manager: ApiManager, create_account_request):
        create_user_request, account_response = create_account_request

        deposit_request = DepositRequest(
            accountId=account_response.id,
            amount=1000
        )

        deposit_response = api_manager.user_steps.deposit(
            username=create_user_request.username,
            password=create_user_request.password,
            deposit_request=deposit_request
        )

        assert deposit_response.balance == 1000

        deposit_from_db = Account.get_account_by_id(db_session, account_response.id)
        assert deposit_from_db.balance == 1000, "Баланс в БД не соответствует ожидаемому"

    @pytest.mark.parametrize("amount", [999, 9001, 0, -100])
    def test_deposit_invalid(self, db_session: Session, api_manager: ApiManager, create_account_request, amount: int):
        create_user_request, account_response = create_account_request

        deposit_request = DepositRequest(accountId=account_response.id, amount=amount)

        api_manager.user_steps.deposit_invalid(
            username=create_user_request.username,
            password=create_user_request.password,
            deposit_request=deposit_request
        )

        deposit_from_db_invalid = Account.get_account_by_id(db_session, account_response.id)
        assert deposit_from_db_invalid.balance == 0, "Баланс на счете не должен изменяться в случае недействительного депозита"



# class TestDeposit:
#     @pytest.mark.parametrize(
#         "create_user_request",
#         [RandomModelGenerator.generate(CreateUserRequest)]
#     )
#     def test_deposit_user(self, api_manager: ApiManager, create_user_request: CreateUserRequest):
#         response = api_manager.admin_steps.create_user(create_user_request)
#
#         assert create_user_request.username == response.username
#         assert create_user_request.role == response.role
#
#         login_user_request = LoginUserRequest(username=create_user_request.username, password=create_user_request.password)
#         login_response = api_manager.admin_steps.login_user(login_user_request)
#
#         assert login_user_request.username == login_response.user.username
#
#         create_account_response = api_manager.user_steps.create_account(create_user_request)
#
#         assert create_account_response.balance == 0
#         account_id = create_account_response.id
#
#         deposit_request = DepositRequest(accountId=account_id, amount=1000)
#         deposit_response = api_manager.user_steps.deposit(
#             username=create_user_request.username,
#             password=create_user_request.password,
#             deposit_request=deposit_request
#         )
#
#         assert deposit_response.balance == 1000
#
#     @pytest.mark.parametrize("amount", [999, 9001, 0, -100])
#     def test_deposit_invalid(self, api_manager: ApiManager, create_user_request: CreateUserRequest, amount: int):
#         login_user_request = LoginUserRequest(
#             username=create_user_request.username,
#             password=create_user_request.password
#         )
#         api_manager.admin_steps.login_user(login_user_request)
#
#         account_response = api_manager.user_steps.create_account(create_user_request)
#         account_id = account_response.id
#
#         deposit_request = DepositRequest(accountId=account_id, amount=amount)
#
#         api_manager.user_steps.deposit_invalid(
#             username=create_user_request.username,
#             password=create_user_request.password,
#             deposit_request=deposit_request
#         )
#































