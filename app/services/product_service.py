from typing import List
from sqlalchemy.orm import Session

import models
from dto.product_dto import ProductCreateDTO, ProductFilterDTO

class ProductService:
    def __init__(self, db: Session):
        self.db = db

    def create_product(self, product_dto: ProductCreateDTO) -> models.Product:
        db_product = models.Product(
            name=product_dto.name,
            brand=product_dto.brand,
            price=product_dto.price,
            picture=product_dto.picture,
            skin_type=product_dto.skin_type,
            cruelty_free=product_dto.cruelty_free,
            country=product_dto.country,
        )
        self.db.add(db_product)
        self.db.commit()
        self.db.refresh(db_product)
        return db_product

    def get_filtered_products(self, filter_dto: ProductFilterDTO) -> List[models.Product]:
        query = self.db.query(models.Product)

        if filter_dto.skin_type:
            query = query.filter(models.Product.skin_type == filter_dto.skin_type)
        if filter_dto.budget is not None:
            query = query.filter(models.Product.price <= filter_dto.budget)
        if filter_dto.cruelty_free is not None:
            query = query.filter(models.Product.cruelty_free == filter_dto.cruelty_free)
        if filter_dto.country:
            query = query.filter(models.Product.country == filter_dto.country)

        return query.all()
