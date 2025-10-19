import abc

class PaymentGatewayBase(abc.ABC):
    @abc.abstractmethod
    async def create_payment(self, amount, order_id, user, **kwargs) -> dict:
        pass

    @abc.abstractmethod
    async def verify_payment(self, request_data) -> dict:
        pass

    @abc.abstractmethod
    async def callback_handler(self, request_data) -> dict:
        pass