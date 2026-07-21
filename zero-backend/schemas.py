from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, Field


class ServiceCategoryBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)


class ServiceCategoryCreate(ServiceCategoryBase):
    pass


class ServiceCategoryUpdate(ServiceCategoryBase):
    pass


class ServiceCategory(ServiceCategoryBase):
    id: int


class ServiceBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    category_id: int
    photo: Optional[str] = None
    price: Decimal = Field(..., ge=0, max_digits=10, decimal_places=2)
    description: Optional[str] = None


class ServiceCreate(ServiceBase):
    pass


class ServiceUpdate(ServiceBase):
    pass


class Service(ServiceBase):
    id: int


class ReviewBase(BaseModel):
    full_name: str = Field(..., min_length=1, max_length=255)
    text: str = Field(..., min_length=1)
    rating: int = Field(..., ge=1, le=5)


class ReviewCreate(ReviewBase):
    pass


class ReviewUpdate(ReviewBase):
    pass


class Review(ReviewBase):
    id: int
