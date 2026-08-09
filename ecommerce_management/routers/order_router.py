from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from schemas.order import (
    ApiResponse,
    OrderCreate,
    OrderResponse
)
from services.order_service import (
    create_order,
    get_order_detail
)


router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


@router.post(
    "/",
    response_model=ApiResponse,
    status_code=201
)
def add_order(
    data: OrderCreate,
    db: Session = Depends(get_db)
):
    order = create_order(
        db=db,
        data=data
    )

    return ApiResponse(
        statusCode=201,
        error=None,
        message="Order created successfully",
        data=OrderResponse.model_validate(
            order,
            from_attributes=True
        ).model_dump()
    )


@router.get(
    "/{order_id}",
    response_model=ApiResponse
)
def get_order(
    order_id: int,
    db: Session = Depends(get_db)
):
    data = get_order_detail(
        db=db,
        order_id=order_id
    )

    return ApiResponse(
        statusCode=200,
        error=None,
        message="Get order detail successfully",
        data=data
    )
