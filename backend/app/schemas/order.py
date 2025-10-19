from pydantic import BaseModel
from typing import List
from datetime import datetime

class OrderItemOut(BaseModel):
    product_variant_id: int
    qty: int
    price: float

class OrderOut(BaseModel):
    id: int
    total_amount: float
    shipping_cost: float
    status: str
    items: List[OrderItemOut]
    created_at: datetime

class CreateOrderIn(BaseModel):
    address_id: int