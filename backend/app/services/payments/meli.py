import os
import requests
from .base import PaymentGatewayBase

MELLAT_TERMINAL_ID = os.getenv("MELLAT_TERMINAL_ID", "")
MELLAT_USERNAME = os.getenv("MELLAT_USERNAME", "")
MELLAT_PASSWORD = os.getenv("MELLAT_PASSWORD", "")
MELLAT_API_URL = "https://bpm.shaparak.ir/pgwchannel/services/pgw?wsdl"

class MellatGateway(PaymentGatewayBase):
    def create_payment(self, amount, order_id, user, **kwargs):
        # Using suds or zeep for SOAP requests in real version
        # Here is a simplified mockup for demonstration
        payment_url = f"https://bpm.shaparak.ir/pgwchannel/startpay.mellat?id={order_id}"
        return {"payment_url": payment_url, "order_id": order_id}
    
    def verify_payment(self, request_data):
        # Logic to verify payment via Mellat SOAP API (mocked here)
        return {"status": "verified", "order_id": request_data.get("order_id")}
    
    def callback_handler(self, request_data):
        # Handle Mellat callback
        res = self.verify_payment(request_data)
        return res