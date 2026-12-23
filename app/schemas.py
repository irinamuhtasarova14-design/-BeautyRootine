import re
from typing import Optional
from pydantic import BaseModel, ConfigDict, field_validator

class ProductCreate(BaseModel):
    name: str
    brand: str
    price: int
    picture: Optional[str] = None
    skin_type: str
    cruelty_free: bool = False
    country: str

class ProductResponse(ProductCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)

class UserCreate(BaseModel):
    username: str
    password: str

    @field_validator("password")
    @classmethod
    def validate_password(cls, value: str) -> str:
        if len(value) < 8:
            raise ValueError("Пароль должен содержать минимум 8 символов")
        if not re.search(r"[A-Za-zА-Яа-я]", value):
            raise ValueError("Пароль должен содержать хотя бы одну букву")
        if not re.search(r"\d", value):
            raise ValueError("Пароль должен содержать хотя бы одну цифру")
        if not re.search(r"[!@#$%^&*(),.?\":{}|<>_\-+=\[\]\\\/]", value):
            raise ValueError("Пароль должен содержать хотя бы один спецсимвол (например, ! @ # $ %)")
        return value

class UserResponse(BaseModel):
    id: int
    username: str
    model_config = ConfigDict(from_attributes=True)

class Token(BaseModel):
    access_token: str
    token_type: str
