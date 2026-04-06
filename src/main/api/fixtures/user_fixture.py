import pytest

from src.main.api.fixtures.models.user_fixture_model import UserCreditFixture
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.models.credit_user_request import CreditUserRequest
from src.main.api.models.deposit_request import DepositRequest
from src.main.api.models.login_user_request import LoginUserRequest
from src.main.api.models.create_transfer_request import CreateTransferRequest


@pytest.fixture
def create_user_request(api_manager):
    user_request = CreateUserRequest(username="MaxxCX", password="Pas!sw0rd", role="ROLE_USER")
    api_manager.admin_steps.create_user(user_request)
    return user_request

@pytest.fixture
def login_user_request(api_manager, create_user_request):
    login_request = LoginUserRequest(username=create_user_request.username, password=create_user_request.password)
    api_manager.user_steps.login_user(login_request)
    return login_request

@pytest.fixture
def create_account_request(api_manager, create_user_request):
    response = api_manager.user_steps.create_account(create_user_request)
    return create_user_request, response

@pytest.fixture
def transfer(api_manager, create_user_request, create_account_request):
    create_user_request, first_account_response = create_account_request

    deposit_request = DepositRequest(
        accountId=first_account_response.id,
        amount=1000
    )

    api_manager.user_steps.deposit(
        username=create_user_request.username,
        password=create_user_request.password,
        deposit_request=deposit_request
    )

    second_account_response = api_manager.user_steps.create_account(create_user_request)

    transfer_request = CreateTransferRequest(
        fromAccountId=first_account_response.id,
        toAccountId=second_account_response.id,
        amount=500
    )

    return create_user_request, first_account_response, second_account_response, transfer_request

@pytest.fixture
def credit_role(api_manager):
    user_request = CreateUserRequest(username="MaxxCX", password="Pas!sw0rd", role="ROLE_CREDIT_SECRET")
    api_manager.admin_steps.create_user(user_request)
    return user_request



@pytest.fixture
def user_credit(api_manager, credit_role):
    account_response = api_manager.user_steps.create_account(credit_role)

    credit_user_request = CreditUserRequest(
        accountId=account_response.id,
        amount=5000,
        termMonths=12
    )

    return UserCreditFixture(
        create_user_request=credit_role,
        account_response=account_response,
        credit_user_request=credit_user_request
    )

@pytest.fixture
def user_credit_repay(api_manager, user_credit):
    create_user_request, account_response, credit_user_request = user_credit

    credit_user_response = api_manager.user_steps.credit(
        username=create_user_request.username,
        password=create_user_request.password,
        credit_request=credit_user_request
    )

    credit_id = credit_user_response.creditId
    account_id = account_response.id

    credit_repay_request = CreditRepayRequest(
        creditId=credit_id,
        accountId=account_id,
        amount=5000
    )

    return create_user_request, account_response, credit_repay_request
