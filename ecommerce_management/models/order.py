from datetime import datetime

from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.orm import relationship

from database import Base


class OrderModel(Base):
    __tablename__ = "orders"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True
    )

    order_code = Column(
        String(20),
        unique=True,
        nullable=False
    )

    customer_name = Column(
        String(100),
        nullable=False
    )

    total_amount = Column(
        Float,
        nullable=False,
        default=0.0
    )

    status = Column(
        String(20),
        nullable=False,
        default="PENDING"
    )

    created_at = Column(
        DateTime,
        nullable=False,
        default=datetime.now
    )

    items = relationship(
        "OrderItemModel",
        back_populates="order",
        cascade="all, delete-orphan"
    )
