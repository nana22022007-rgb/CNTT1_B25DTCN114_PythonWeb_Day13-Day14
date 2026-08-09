from sqlalchemy import or_
from sqlalchemy.orm import Session, joinedload

from models.category import CategoryModel
from models.product import ProductModel
from schemas.product import ProductCreate, ProductUpdate


def get_products(
    db: Session,
    category_id: int | None = None,
    search: str | None = None
):
    query = (
        db.query(ProductModel)
        .options(
            joinedload(ProductModel.category)
        )
    )

    if category_id is not None:
        query = query.filter(
            ProductModel.category_id == category_id
        )

    if search:
        keyword = f"%{search}%"

        query = query.filter(
            or_(
                ProductModel.name.ilike(keyword),
                ProductModel.product_code.ilike(keyword)
            )
        )

    return query.all()


def create_product(
    db: Session,
    data: ProductCreate
):
    product_code = data.product_code.strip().upper()

    existing_product = (
        db.query(ProductModel)
        .filter(
            ProductModel.product_code == product_code
        )
        .first()
    )

    if existing_product:
        return None, "Product code already exists", 400

    category = (
        db.query(CategoryModel)
        .filter(
            CategoryModel.id == data.category_id
        )
        .first()
    )

    if not category:
        return None, "Category not found", 404

    product = ProductModel(
        product_code=product_code,
        name=data.name.strip(),
        price=data.price,
        stock_quantity=data.stock_quantity,
        category_id=data.category_id
    )

    db.add(product)
    db.commit()
    db.refresh(product)

    return product, None, 201


def update_product(
    db: Session,
    product_id: int,
    data: ProductUpdate
):
    product = (
        db.query(ProductModel)
        .filter(
            ProductModel.id == product_id
        )
        .first()
    )

    if not product:
        return None, "Product not found", 404

    update_data = data.model_dump(
        exclude_unset=True
    )

    for key, value in update_data.items():
        setattr(product, key, value)

    db.commit()
    db.refresh(product)

    return product, None, 200


def delete_category(
    db: Session,
    category_id: int
):
    category = (
        db.query(CategoryModel)
        .filter(
            CategoryModel.id == category_id
        )
        .first()
    )

    if not category:
        return False, "Category not found", 404

    product = (
        db.query(ProductModel)
        .filter(
            ProductModel.category_id == category_id
        )
        .first()
    )

    if product:
        return False, "Category still contains products", 400

    db.delete(category)
    db.commit()

    return True, None, 200
