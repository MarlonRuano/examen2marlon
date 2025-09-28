from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.models.product import Product
from app.schemas.product import ProductCreate, ProductOut, ProductUpdate

router = APIRouter(prefix="/api/v1/productos", tags=["Productos"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=ProductOut, status_code=status.HTTP_201_CREATED)
def crear_producto(payload: ProductCreate, db: Session = Depends(get_db)):
    # SKU único
    if db.query(Product).filter(Product.sku == payload.sku).first():
        raise HTTPException(status_code=400, detail="SKU ya existe")
    obj = Product(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.get("/", response_model=list[ProductOut])
def listar_productos(db: Session = Depends(get_db)):
    return db.query(Product).order_by(Product.id).all()

@router.get("/{producto_id}", response_model=ProductOut)
def obtener_producto(producto_id: int, db: Session = Depends(get_db)):
    obj = db.get(Product, producto_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return obj

@router.put("/{producto_id}", response_model=ProductOut)
def actualizar_producto(producto_id: int, payload: ProductUpdate, db: Session = Depends(get_db)):
    obj = db.get(Product, producto_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    for k, v in payload.model_dump(exclude_unset=True).items():
        setattr(obj, k, v)
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.delete("/{producto_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_producto(producto_id: int, db: Session = Depends(get_db)):
    obj = db.get(Product, producto_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    db.delete(obj)
    db.commit()
    return
