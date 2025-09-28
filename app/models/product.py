from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer, Numeric, Boolean, func, text, DateTime, CheckConstraint, UniqueConstraint
from sqlalchemy.orm import declarative_base

Base = declarative_base()

CATEGORIAS_VALIDAS = ("Pan", "Pastelería", "Bebidas", "Otros")

class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    nombre: Mapped[str] = mapped_column(String(150), nullable=False)
    sku: Mapped[str] = mapped_column(String(20), nullable=False, unique=True, index=True)
    categoria: Mapped[str] = mapped_column(String(20), nullable=False)
    precio_unitario: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    stock: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    disponible: Mapped[bool] = mapped_column(Boolean, nullable=False, server_default=text("true"))
    from datetime import datetime
    fecha_registro: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    fecha_actualizacion: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    __table_args__ = (
        UniqueConstraint('sku', name='uq_products_sku'),
        CheckConstraint('precio_unitario > 0', name='ck_products_precio_positive'),
        CheckConstraint('stock >= 0', name='ck_products_stock_nonneg'),
    )
