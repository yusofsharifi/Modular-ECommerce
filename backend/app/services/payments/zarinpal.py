import os
import httpx
from .base import PaymentGatewayBase

ZARINPAL_MERCHANT_ID = os.getenv("ZARINPAL_MERCHANT_ID", "")
ZARINPAL_API_URL = "https://api.zarinpal.com/pg/v4/payment"

class ZarinpalGateway(PaymentGatewayBase):
    async def create_payment(self, amount, order_id, user, **kwargs):
        data = {
            "merchant_id": ZARINPAL_MERCHANT_ID,
            "amount": amount,
            "callback_url": f"{os.getenv('PAYMENT_CALLBACK_URL')}/zarinpal",
            "description": f"Order #{order_id}",
            "metadata": {"email": user.email, "mobile": user.phone},
        }
        async with httpx.AsyncClient() as client:
            res = await client.post(f"{ZARINPAL_API_URL}/request.json", json=data)
            result = res.json()
            if result.get("data") and result["data"].get("code") == 100:
                authority = result["data"]["authority"]
                payment_url = f"https://www.zarinpal.com/pg/StartPay/{authority}"
                return {"payment_url": payment_url, "authority": authority}
            else:
                raise Exception(f"Zarinpal error: {result.get('errors')}")
    
    async def verify_payment(self, request_data):
        authority = request_data.get("Authority")
        amount = request_data.get("Amount")
        data = {
            "merchant_id": ZARINPAL_MERCHANT_ID,
            "authority": authority,
            "amount": amount,
        }
        async with httpx.AsyncClient() as client:
            res = await client.post(f"{ZARINPAL_API_URL}/verify.json", json=data)
            return res.json()
    
    async def callback_handler(self, request_data):
        # Called by Zarinpal after user pays
        status = request_data.get("Status")
        authority = request_data.get("Authority")
        if status == "OK" and authority:
            verify_result = await self.verify_payment(request_data)
            return verify_result
        else:
            return {"status": "failed", "authority": authority}