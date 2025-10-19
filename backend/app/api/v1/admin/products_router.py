from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete
from app.db.session import get_db
from app.models.product import Product
from app.schemas.user import UserOut
from app.api.v1.auth.router import require_role
from app.schemas.product import ProductCreate, ProductUpdate

router = APIRouter(prefix="/admin/products", tags=["Admin Products"])

@router.get("", response_model=list[ProductCreate])
async def list_products(db: AsyncSession = Depends(get_db), admin=Depends(require_role("admin"))):
    result = await db.execute(select(Product))
    products = result.scalars().all()
    return products

@router.post("", response_model=ProductCreate)
async def create_product(product_in: ProductCreate, db: AsyncSession = Depends(get_db), admin=Depends(require_role("admin"))):
    product = Product(**product_in.dict())
    db.add(product)
    await db.commit()
    await db.refresh(product)
    return product

@router.put("/{product_id}", response_model=ProductCreate)
async def update_product(product_id: int, product_in: ProductUpdate, db: AsyncSession = Depends(get_db), admin=Depends(require_role("admin"))):
    result = await db.execute(select(Product).where(Product.id == product_id))
    product = result.scalars().first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    for k, v in product_in.dict(exclude_unset=True).items():
        setattr(product, k, v)
    db.add(product)
    await db.commit()
    await db.refresh(product)
    return product

@router.delete("/{product_id}")
async def delete_product(product_id: int, db: AsyncSession = Depends(get_db), admin=Depends(require_role("admin"))):
    await db.execute(delete(Product).where(Product.id == product_id))
    await db.commit()
    return {"detail": "Deleted"}