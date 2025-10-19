"""create products, product_variants, categories

Revision ID: 20251019_01
Revises: 
Create Date: 2025-10-19 14:05:00.000000

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = '20251019_01'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    # Products
    op.create_table(
        'products',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('title', sa.String(), nullable=False, index=True),
        sa.Column('slug', sa.String(), nullable=False, unique=True, index=True),
        sa.Column('description', sa.Text()),
        sa.Column('base_price', sa.Float(), nullable=False),
        sa.Column('brand_id', sa.Integer(), index=True),
        sa.Column('attributes', postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.Column('created_at', sa.Text(), server_default=sa.text('NOW()')),
    )
    op.create_index('ix_products_title_tsv', 'products', [sa.text("to_tsvector('english', title)")], postgresql_using='gin')
    op.create_index('ix_products_attributes_jsonb', 'products', ['attributes'], postgresql_using='gin')

    # Product Variants
    op.create_table(
        'product_variants',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('product_id', sa.Integer(), sa.ForeignKey('products.id', ondelete="CASCADE")),
        sa.Column('sku', sa.String(), unique=True, index=True),
        sa.Column('price', sa.Float(), nullable=False),
        sa.Column('stock', sa.Integer(), default=0),
        sa.Column('attributes', postgresql.JSONB(astext_type=sa.Text()), nullable=True),
        sa.Column('images', postgresql.ARRAY(sa.String()), nullable=True),
    )

    # Categories
    op.create_table(
        'categories',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('name', sa.String(), nullable=False, unique=True),
        sa.Column('parent_id', sa.Integer(), sa.ForeignKey('categories.id'), nullable=True),
    )

def downgrade():
    op.drop_table('product_variants')
    op.drop_table('products')
    op.drop_table('categories')