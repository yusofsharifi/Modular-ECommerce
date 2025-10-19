from .zarinpal import ZarinpalGateway
from .meli import MellatGateway

gateway_map = {
    "zarinpal": ZarinpalGateway(),
    "meli": MellatGateway(),
}

def get_gateway(name):
    return gateway_map.get(name)