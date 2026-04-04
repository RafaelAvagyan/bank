from src.main.api.requests.requester import Requester
from src.main.api.models.create_transfer_request import CreateTransferRequest
from src.main.api.models.create_transfer_response import CreateTransferResponse
import requests

class TransferRequester(Requester):
    def post(self, transfer_request: CreateTransferRequest) -> CreateTransferResponse:
        url=f"{self.base_url}/account/transfer"
        response = requests.post(
            url=url,
            json=transfer_request.model_dump(),
            headers=self.headers
        )
        self.response_spec(response)
        return CreateTransferResponse(**response.json())
