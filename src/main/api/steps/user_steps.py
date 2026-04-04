from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.requesters.crud_requester import CrudRequester
from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.models.create_transfer_request import CreateTransferRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.models.credit_user_request import CreditUserRequest
from src.main.api.models.deposit_request import DepositRequest
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps


class UserSteps(BaseSteps):
    def create_account(self, create_user_request:CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.CREATE_ACCOUNT,
            ResponseSpecs.request_created()
        ).post()
        return response

    def deposit(self, username: str, password: str, deposit_request:DepositRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=username, password=password),
            Endpoint.CREATE_DEPOSIT,
            ResponseSpecs.request_ok()
        ).post(deposit_request)
        return response

    def deposit_invalid(self, username: str, password: str, deposit_request: DepositRequest):
        CrudRequester(
            RequestSpecs.auth_headers(username=username, password=password),
            Endpoint.CREATE_DEPOSIT,
            ResponseSpecs.request_bad()
        ).post(deposit_request)

    def credit(self, username: str, password: str, credit_request: CreditUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=username, password=password),
            Endpoint.CREDIT_USER,
            ResponseSpecs.request_created()
        ).post(credit_request)
        return response

    def transfer(self, username: str, password: str, transfer_request: CreateTransferRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=username, password=password),
            Endpoint.TRANSFER_USER,
            ResponseSpecs.request_ok()
        ).post(transfer_request)
        return response

    def credit_repay(self, username: str, password: str, credit_repay_request: CreditRepayRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=username, password=password),
            Endpoint.CREDIT_REPAY,
            ResponseSpecs.request_ok()
        ).post(credit_repay_request)
        return response