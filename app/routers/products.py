from typing import List, Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

import models, schemas, auth
from database import get_db
from dto.product_dto import ProductCreateDTO, ProductFilterDTO
from services.product_service import ProductService

router = APIRouter(prefix="/products", tags=["Косметика"])

@router.post("/", response_model=schemas.ProductResponse)
def create_product(
    product: schemas.ProductCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    product_dto = ProductCreateDTO(**product.model_dump())
    service = ProductService(db)
    return service.create_product(product_dto)

@router.get("/", response_model=List[schemas.ProductResponse])
def filter_products(
    skin_type: Optional[str] = Query(None, description="Тип кожи: dry, oily, combo, sensitive, normal, all"),
    budget: Optional[int] = Query(None, description="Максимальная цена"),
    cruelty_free: Optional[bool] = Query(None, description="Не тестируется на животных"),
    country: Optional[str] = Query(None, description="Страна: Korea, Russia"),
    db: Session = Depends(get_db)
):
    filter_dto = ProductFilterDTO(
        skin_type=skin_type,
        budget=budget,
        cruelty_free=cruelty_free,
        country=country
    )
    service = ProductService(db)
    return service.get_filtered_products(filter_dto)

@router.get("/exchange-rate")
def get_exchange_rate(db: Session = Depends(get_db)):
    service = ProductService(db)
    usd_to_rub = service.get_usd_rate()
    if usd_to_rub is None:
        return {"currency": "USD", "rate_rub": None, "status": "unavailable"}
    return {"currency": "USD", "rate_rub": usd_to_rub, "source": "ЦБ РФ (cbr-xml-daily.ru)"}