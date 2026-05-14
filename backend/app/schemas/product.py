from pydantic import BaseModel

class ProductCreate(BaseModel):
    category_id: int
    title: str
    description: str
    price: float
    stock: int = 0

class ProductOut(BaseModel):
    id: int
    title: str
    price: float
    currency: str
    stock: int

    class Config:
        from_attributes = True
