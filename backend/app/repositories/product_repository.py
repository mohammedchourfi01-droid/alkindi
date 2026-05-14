from sqlalchemy.orm import Session
from app.models.entities import Product

class ProductRepository:
    def __init__(self, db: Session):
        self.db = db

    def list(self, skip: int = 0, limit: int = 20, search: str | None = None):
        q = self.db.query(Product)
        if search:
            q = q.filter(Product.title.ilike(f"%{search}%"))
        return q.offset(skip).limit(limit).all()

    def create(self, **kwargs) -> Product:
        item = Product(**kwargs)
        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)
        return item
