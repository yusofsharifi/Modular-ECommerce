from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete
from app.db.session import get_db
from app.models.cart import CartItem
from app.schemas.cart import CartItemIn, CartOut
from app.api.v1.auth.router import get_current_user

router = APIRouter(prefix="/cart", tags=["Cart"])

@router.post("/add", response_model=CartOut)
async def add_to_cart(
    item: CartItemIn,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    cart_item = CartItem(
        user_id=user.id,
        product_variant_id=item.product_variant_id,
        quantity=item.quantity
    )
    db.add(cart_item)
    await db.commit()
    # Return full cart
    result = await db.execute(select(CartItem).where(CartItem.user_id == user.id))
    items = result.scalars().all()
    return CartOut(items=[CartItemIn(product_variant_id=i.product_variant_id, quantity=i.quantity) for i in items])

@router.post("/remove")
async def remove_from_cart(
    item: CartItemIn,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    await db.execute(
        delete(CartItem).where(
            CartItem.user_id == user.id,
            CartItem.product_variant_id == item.product_variant_id
        )
    )
    await db.commit()
    return {"detail": "Removed"}

@router.get("", response_model=CartOut)
async def list_cart(
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    result = await db.execute(select(CartItem).where(CartItem.user_id == user.id))
    items = result.scalars().all()
    return CartOut(items=[CartItemIn(product_variant_id=i.product_variant_id, quantity=i.quantity) for i in items])