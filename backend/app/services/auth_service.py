from fastapi import HTTPException, status
from app.core.security import create_access_token, hash_password, verify_password
from app.repositories.user_repository import UserRepository
from app.models.enums import Role

class AuthService:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def register(self, full_name: str, email: str, password: str):
        if self.repo.get_by_email(email):
            raise HTTPException(status_code=409, detail="Email already registered")
        user = self.repo.create(full_name=full_name, email=email, password_hash=hash_password(password), role=Role.CUSTOMER.value)
        return create_access_token(str(user.id))

    def login(self, email: str, password: str):
        user = self.repo.get_by_email(email)
        if not user or not verify_password(password, user.password_hash):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
        return create_access_token(str(user.id))
