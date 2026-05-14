from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.api.deps import require_role
from app.db.session import get_db
from app.models.enums import Role
from app.repositories.product_repository import ProductRepository
from app.schemas.product import ProductCreate, ProductOut
from app.services.product_service import ProductService

router = APIRouter(prefix="/products", tags=["products"])

@router.get("", response_model=list[ProductOut])
def list_products(skip: int = 0, limit: int = Query(20, le=100), search: str | None = None, db: Session = Depends(get_db)):
    return ProductService(ProductRepository(db)).list_products(skip, limit, search)

@router.post("", response_model=ProductOut)
def create_product(payload: ProductCreate, user=Depends(require_role(Role.VENDOR.value, Role.SUPER_ADMIN.value)), db: Session = Depends(get_db)):
    return ProductService(ProductRepository(db)).create_product(user.id, payload)
