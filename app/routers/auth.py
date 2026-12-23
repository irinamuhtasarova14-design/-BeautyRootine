from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
import schemas
from database import get_db
from dto.user_dto import UserCreateDTO
from services.auth_service import AuthService

router = APIRouter(tags=["Авторизация"])

@router.post("/register/", response_model=schemas.UserResponse)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    user_dto = UserCreateDTO(**user.model_dump())
    service = AuthService(db)
    try:
        return service.register_user(user_dto)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/login/", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    service = AuthService(db)
    token = service.authenticate_user(form_data.username, form_data.password)
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверный логин или пароль"
        )
    return {"access_token": token, "token_type": "bearer"}
