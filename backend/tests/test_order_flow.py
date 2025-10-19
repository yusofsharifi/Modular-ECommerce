import pytest
from fastapi.testclient import TestClient
from app.main import app

@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c

def test_order_creation_flow(client):
    # Register and login
    reg = client.post("/auth/register", json={
        "name": "Buyer",
        "email": "buyer@example.com",
        "phone": "09111111111",
        "password": "buyerpass"
    })
    assert reg.status_code == 200

    login = client.post("/auth/login", json={
        "email": "buyer@example.com",
        "password": "buyerpass"
    })
    tokens = login.json()
    headers = {"Authorization": f"Bearer {tokens['access_token']}"}

    # Add product and variant (admin, simplified)
    product = {
        "title": "Test Product",
        "slug": "test-product",
        "description": "desc",
        "base_price": 500,
        "brand_id": 1
    }
    prod = client.post("/admin/products", json=product, headers=headers)
    prod_id = prod.json()["id"]
    variant = {
        "product_id": prod_id,
        "sku": "TP-001",
        "price": 500,
        "stock": 10
    }
    client.post("/admin/product-variants", json=variant, headers=headers)

    # Add to cart
    cart_item = {
        "product_variant_id": 1,
        "quantity": 2
    }
    client.post("/cart/add", json=cart_item, headers=headers)

    # Create order
    order_in = {"address_id": 1}
    order_resp = client.post("/orders", json=order_in, headers=headers)
    assert order_resp.status_code == 200
    order = order_resp.json()
    assert order["total_amount"] == 1000
    assert order["status"] == "pending"