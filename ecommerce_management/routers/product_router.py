from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from schemas.product import (
    ApiResponse,
    ProductCreate,
    ProductUpdate,
    ProductResponse
)
from services.product_service import (
    get_products,
    create_product,
    update_product,
    delete_category
)


router = APIRouter(
    tags=["Products & Categories"]
)


@router.get(
    "/products/",
    response_model=ApiResponse
)
def get_all_products(
    category_id: int | None = None,
    search: str | None = None,
    db: Session = Depends(get_db)
):
    products = get_products(
        db=db,
        category_id=category_id,
        search=search
    )

    return ApiResponse(
        statusCode=200,
        error=None,
        message="Get products successfully",
        data=[
            ProductResponse.model_validate(product).model_dump()
            for product in products
        ]
    )


@router.post(
    "/products/",
    response_model=ApiResponse,
    status_code=201
)
def add_product(
    data: ProductCreate,
    db: Session = Depends(get_db)
):
    product, error, status_code = create_product(
        db=db,
        data=data
    )

    if error:
        raise HTTPException(
            status_code=status_code,
            detail=error
        )

    return ApiResponse(
        statusCode=201,
        error=None,
        message="Product created successfully",
        data=ProductResponse.model_validate(product).model_dump()
    )


@router.put(
    "/products/{product_id}",
    response_model=ApiResponse
)
def update_product_api(
    product_id: int,
    data: ProductUpdate,
    db: Session = Depends(get_db)
):
    product, error, status_code = update_product(
        db=db,
        product_id=product_id,
        data=data
    )

    if error:
        raise HTTPException(
            status_code=status_code,
            detail=error
        )

    return ApiResponse(
        statusCode=200,
        error=None,
        message="Product updated successfully",
        data=ProductResponse.model_validate(product).model_dump()
    )


@router.delete(
    "/categories/{category_id}",
    response_model=ApiResponse
)
def remove_category(
    category_id: int,
    db: Session = Depends(get_db)
):
    success, error, status_code = delete_category(
        db=db,
        category_id=category_id
    )

    if error:
        raise HTTPException(
            status_code=status_code,
            detail=error
        )

    return ApiResponse(
        statusCode=200,
        error=None,
        message="Category deleted successfully",
        data=None
    )
