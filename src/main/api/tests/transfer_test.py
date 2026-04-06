import requests
import pytest
from sqlalchemy.orm import Session
from src.main.api.db.crud.account_crud import AccountCrudDb as Account

from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_transfer_request import CreateTransferRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_request import DepositRequest
from src.main.api.models.login_user_request import LoginUserRequest



class TestTransfer:
    def test_transfer_user(self, db_session:Session, api_manager, transfer):
        create_user_request, first_account_response, second_account_response, transfer_request = transfer

        transfer_response = api_manager.user_steps.transfer(
            username=create_user_request.username,
            password=create_user_request.password,
            transfer_request=transfer_request
        )


        assert transfer_response.fromAccountIdBalance == 500

        transfer_from_db_first = Account.get_account_by_id(db_session, first_account_response.id)
        transfer_from_db_second = Account.get_account_by_id(db_session, second_account_response.id)

        assert transfer_from_db_first.balance == 500, "Баланс отправителя некорректный"
        assert transfer_from_db_second.balance == 500, "Баланс отправителя некорректный"




# class TestTransfer:
#     @pytest.mark.parametrize(
#         "create_user_request",
#         [RandomModelGenerator.generate(CreateUserRequest)]
#     )
#     def test_transfer_user(self, api_manager, create_user_request):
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
#         account_ids = []
#
#         for i in range(2):
#             create_account_response = api_manager.user_steps.create_account(create_user_request)
#             assert create_account_response.balance == 0
#             account_ids.append(create_account_response.id)
#
#         deposit_request = DepositRequest(accountId=account_ids[0], amount=1000)
#         deposit_response = api_manager.user_steps.deposit(
#             username=create_user_request.username,
#             password=create_user_request.password,
#             deposit_request=deposit_request
#         )
#
#         assert deposit_response.balance == 1000
#
#         create_transfer_request = CreateTransferRequest(
#             fromAccountId=account_ids[0],
#             toAccountId=account_ids[1],
#             amount=500,
#         )
#
#         transfer_response = api_manager.user_steps.transfer(
#             username=create_user_request.username,
#             password=create_user_request.password,
#             transfer_request=create_transfer_request
#         )
#
#         assert transfer_response.fromAccountIdBalance == 500
