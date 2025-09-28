"""create products table

Revision ID: 0001_create_products
Revises: 
Create Date: 2025-09-27 00:00:00
"""

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '0001_create_products'
down_revision = None
branch_labels = None
depends_on = None

def upgrade() -> None:
    op.create_table(
        'products',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('nombre', sa.String(length=150), nullable=False),
        sa.Column('sku', sa.String(length=20), nullable=False),
        sa.Column('categoria', sa.String(length=20), nullable=False),
        sa.Column('precio_unitario', sa.Numeric(10,2), nullable=False),
        sa.Column('stock', sa.Integer(), nullable=False, server_default='0'),
        sa.Column('disponible', sa.Boolean(), nullable=False, server_default=sa.text('true')),
        sa.Column('fecha_registro', sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.Column('fecha_actualizacion', sa.DateTime(timezone=True), nullable=False, server_default=sa.func.now()),
        sa.UniqueConstraint('sku', name='uq_products_sku'),
    )
    op.create_check_constraint('ck_products_precio_positive', 'products', 'precio_unitario > 0')
    op.create_check_constraint('ck_products_stock_nonneg', 'products', 'stock >= 0')

def downgrade() -> None:
    op.drop_constraint('ck_products_precio_positive', 'products', type_='check')
    op.drop_constraint('ck_products_stock_nonneg', 'products', type_='check')
    op.drop_constraint('uq_products_sku', 'products', type_='unique')
    op.drop_table('products')
