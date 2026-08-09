from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class ProductCreate(BaseModel):
    product_code: str = Field(
        min_length=4,
        max_length=10
    )

    name: str = Field(
        min_length=2,
        max_length=100
    )

    price: float = Field(
        gt=0
    )

    stock_quantity: int = Field(
        ge=0
    )

    category_id: int


class ProductUpdate(BaseModel):
    price: float | None = Field(
        default=None,
        gt=0
    )

    stock_quantity: int | None = Field(
        default=None,
        ge=0
    )


class CategoryResponse(BaseModel):
    id: int
    name: str
    description: str | None = None

    model_config = ConfigDict(from_attributes=True)


class ProductResponse(BaseModel):
    id: int
    product_code: str
    name: str
    price: float
    stock_quantity: int
    category_id: int
    category: CategoryResponse | None = None

    model_config = ConfigDict(from_attributes=True)


class ApiResponse(BaseModel):
    statusCode: int
    error: str | None = None
    message: str
    data: Any = None
