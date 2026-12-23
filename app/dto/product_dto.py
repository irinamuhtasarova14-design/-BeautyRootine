from dataclasses import dataclass
from typing import Optional

@dataclass
class ProductCreateDTO:
    name: str
    brand: str
    country: str
    price: int
    skin_type: str
    cruelty_free: bool = False
    picture: Optional[str] = None

@dataclass
class ProductFilterDTO:
    skin_type: Optional[str] = None
    budget: Optional[int] = None
    cruelty_free: Optional[bool] = None
    country: Optional[str] = None
