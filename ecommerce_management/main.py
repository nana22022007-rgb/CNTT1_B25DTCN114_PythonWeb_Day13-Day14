from fastapi import FastAPI, Request, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from database import Base, engine

# Import toàn bộ Models để SQLAlchemy đăng ký metadata
from models.category import CategoryModel
from models.product import ProductModel
from models.order import OrderModel
from models.order_item import OrderItemModel

from routers.product_router import router as product_router
from routers.order_router import router as order_router


app = FastAPI(
    title="Ecommerce Management API",
    description="Hệ thống quản lý sản phẩm và đơn hàng",
    version="1.0.0"
)


# Tự động tạo bảng nếu chưa tồn tại
Base.metadata.create_all(bind=engine)


@app.exception_handler(HTTPException)
async def http_exception_handler(
    request: Request,
    exc: HTTPException
):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "statusCode": exc.status_code,
            "error": str(exc.detail),
            "message": "Request failed",
            "data": None
        }
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    return JSONResponse(
        status_code=422,
        content={
            "statusCode": 422,
            "error": "Validation Error",
            "message": "Invalid request data",
            "data": exc.errors()
        }
    )


app.include_router(product_router)
app.include_router(order_router)


@app.get("/")
def root():
    return {
        "statusCode": 200,
        "error": None,
        "message": "Ecommerce Management API is running",
        "data": None
    }
