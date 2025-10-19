from sqlalchemy import Column, Integer, String, Text, Float, ForeignKey, JSON, ARRAY, Index
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import JSONB, ARRAY as PG_ARRAY
from sqlalchemy.sql import func
from app.models.base import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    title = Column(String, index=True, nullable=False)
    slug = Column(String, unique=True, index=True, nullable=False)
    description = Column(Text)
    base_price = Column(Float, nullable=False)
    brand_id = Column(Integer, index=True)
    attributes = Column(JSONB, nullable=True)  # Flexible attributes
    created_at = Column(Text, server_default=func.now())

    variants = relationship("ProductVariant", back_populates="product")

    __table_args__ = (
        Index("ix_products_title_tsv", func.to_tsvector('english', title), postgresql_using="gin"),
        Index("ix_products_attributes_jsonb", attributes, postgresql_using="gin"),
    )

class ProductVariant(Base):
    __tablename__ = "product_variants"

    id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey("products.id", ondelete="CASCADE"))
    sku = Column(String, unique=True, index=True)
    price = Column(Float, nullable=False)
    stock = Column(Integer, default=0)
    attributes = Column(JSONB, nullable=True)
    images = Column(PG_ARRAY(String), nullable=True)

    product = relationship("Product", back_populates="variants")