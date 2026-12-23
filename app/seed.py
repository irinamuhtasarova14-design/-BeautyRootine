import csv
import models
from database import SessionLocal, engine
from dto.product_dto import ProductCreateDTO
from services.product_service import ProductService
from pathlib import Path

models.Base.metadata.create_all(bind=engine)

current_file_path = Path(__file__).resolve().parent
project_root_file_path = current_file_path.parent
csv_path = project_root_file_path / "data" / "products_catalog.csv"

def load_products_from_csv(filepath: Path = csv_path):
    db = SessionLocal()
    service = ProductService(db)

    try:
        if db.query(models.Product).first():
            print("База данных уже содержит товары. Загрузка отменена")
            return

        with open(filepath, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            count = 0
            for row in reader:
                product_dto = ProductCreateDTO(
                    name=row["name"],
                    brand=row["brand"],
                    price=int(row["price"]),
                    picture=row["picture"],
                    skin_type=row["skin_type"],
                    cruelty_free=(row["cruelty_free"].strip().lower() == "true"),
                    country=row["country"]
                )
                service.create_product(product_dto)
                count += 1

        print(f"Успешно загружено {count} товаров в базу данных!")
    finally:
        db.close()

if __name__ == "__main__":
    load_products_from_csv()
