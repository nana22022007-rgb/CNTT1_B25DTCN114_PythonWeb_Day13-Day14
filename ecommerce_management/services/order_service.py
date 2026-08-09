from fastapi import HTTPException
from sqlalchemy.orm import Session, joinedload

from models.order import OrderModel
from models.order_item import OrderItemModel
from models.product import ProductModel
from schemas.order import OrderCreate


def generate_order_code(db: Session):
    count = db.query(OrderModel).count()
    return f"ORD{count + 1:03d}"


def create_order(
    db: Session,
    data: OrderCreate
):
    try:
        # Gom tổng số lượng nếu cùng một product xuất hiện nhiều lần
        requested_quantity = {}

        for item in data.items:
            requested_quantity[item.product_id] = (
                requested_quantity.get(item.product_id, 0)
                + item.quantity
            )

        # Kiểm tra product và tồn kho trước khi thay đổi dữ liệu
        products = {}

        for product_id, quantity in requested_quantity.items():
            product = (
                db.query(ProductModel)
                .filter(
                    ProductModel.id == product_id
                )
                .first()
            )

            if not product:
                raise HTTPException(
                    status_code=404,
                    detail=f"Product {product_id} not found"
                )

            if quantity > product.stock_quantity:
                raise HTTPException(
                    status_code=400,
                    detail=f"Out of Stock: {product.name}"
                )

            products[product_id] = product

        # Tạo order
        order = OrderModel(
            order_code=generate_order_code(db),
            customer_name=data.customer_name.strip(),
            total_amount=0.0,
            status="PENDING"
        )

        db.add(order)
        db.flush()

        total_amount = 0.0

        # Tạo order items + tính tiền
        for item in data.items:
            product = products[item.product_id]

            subtotal = product.price * item.quantity
            total_amount += subtotal

            order_item = OrderItemModel(
                order_id=order.id,
                product_id=product.id,
                quantity=item.quantity,
                unit_price=product.price
            )

            db.add(order_item)

        # Trừ kho
        for product_id, quantity in requested_quantity.items():
            products[product_id].stock_quantity -= quantity

        order.total_amount = total_amount
        order.status = "COMPLETED"

        # Một transaction duy nhất
        db.commit()
        db.refresh(order)

        return order

    except HTTPException:
        db.rollback()
        raise

    except Exception as e:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail=f"Internal Server Error: {str(e)}"
        )


def get_order_detail(
    db: Session,
    order_id: int
):
    order = (
        db.query(OrderModel)
        .options(
            joinedload(OrderModel.items)
            .joinedload(OrderItemModel.product)
        )
        .filter(
            OrderModel.id == order_id
        )
        .first()
    )

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    items = []

    for item in order.items:
        items.append({
            "id": item.id,
            "product_id": item.product_id,
            "product_name": item.product.name,
            "quantity": item.quantity,
            "unit_price": item.unit_price,
            "subtotal": item.quantity * item.unit_price
        })

    return {
        "id": order.id,
        "order_code": order.order_code,
        "customer_name": order.customer_name,
        "total_amount": order.total_amount,
        "status": order.status,
        "created_at": order.created_at,
        "items": items
    }
