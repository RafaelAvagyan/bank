from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.deposit_request import DepositRequest
from src.main.api.models.login_user_request import LoginUserRequest
import pytest

class TestDeposit:
    @pytest.mark.parametrize(
        "create_user_request",
        [RandomModelGenerator.generate(CreateUserRequest)]
    )
    def test_deposit_user(self, api_manager, create_user_request):
        response = api_manager.admin_steps.create_user(create_user_request)

        assert create_user_request.username == response.username
        assert create_user_request.role == response.role

        login_user_request = LoginUserRequest(username=create_user_request.username, password=create_user_request.password)
        login_response = api_manager.admin_steps.login_user(login_user_request)

        assert login_user_request.username == login_response.user.username

        create_account_response = api_manager.user_steps.create_account(create_user_request)

        assert create_account_response.balance == 0
        account_id = create_account_response.id

        deposit_request = DepositRequest(accountId=account_id, amount=1000)
        deposit_response = api_manager.user_steps.deposit(
            username=create_user_request.username,
            password=create_user_request.password,
            deposit_request=deposit_request
        )

        assert deposit_response.balance == 1000

    @pytest.mark.parametrize("amount", [999, 9001, 0, -100])
    def test_deposit_invalid(self, api_manager, create_user_request, amount):
        login_user_request = LoginUserRequest(
            username=create_user_request.username,
            password=create_user_request.password
        )
        api_manager.admin_steps.login_user(login_user_request)

        account_response = api_manager.user_steps.create_account(create_user_request)
        account_id = account_response.id

        deposit_request = DepositRequest(accountId=account_id, amount=amount)

        api_manager.user_steps.deposit_invalid(
            username=create_user_request.username,
            password=create_user_request.password,
            deposit_request=deposit_request
        )
































