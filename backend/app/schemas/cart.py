from pydantic import BaseModel
from typing import List

class CartItemIn(BaseModel):
    product_variant_id: int
    quantity: int

class CartItemOut(BaseModel):
    id: int
    product_variant_id: int
    quantity: int

class CartOut(BaseModel):
    items: List[CartItemOut]