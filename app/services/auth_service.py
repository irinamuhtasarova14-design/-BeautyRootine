from typing import Optional
from sqlalchemy.orm import Session
import models
import auth
from dto.user_dto import UserCreateDTO

class AuthService:
    def __init__(self, db: Session):
        self.db = db

    def register_user(self, user_dto: UserCreateDTO) -> models.User:
        existing_user = self.db.query(models.User).filter(
            models.User.username == user_dto.username
        ).first()
        if existing_user:
            raise ValueError("Пользователь с таким именем уже существует")

        new_user = models.User(
            username=user_dto.username,
            hashed_password=auth.get_password_hash(user_dto.password)
        )
        self.db.add(new_user)
        self.db.commit()
        self.db.refresh(new_user)
        return new_user

    def authenticate_user(self, username: str, password: str) -> Optional[str]:
        user = self.db.query(models.User).filter(models.User.username == username).first()
        if not user or not auth.verify_password(password, user.hashed_password):
            return None
        return auth.create_access_token(data={"sub": user.username})
