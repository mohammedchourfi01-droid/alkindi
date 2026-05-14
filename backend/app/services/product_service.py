from app.repositories.product_repository import ProductRepository

class ProductService:
    def __init__(self, repo: ProductRepository):
        self.repo = repo

    def list_products(self, skip: int, limit: int, search: str | None):
        return self.repo.list(skip=skip, limit=limit, search=search)

    def create_product(self, vendor_id: int, payload):
        return self.repo.create(vendor_id=vendor_id, **payload.model_dump())
