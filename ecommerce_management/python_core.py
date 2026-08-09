import re


# =========================================================
# PHẦN 1.1 - CHUẨN HÓA & VALIDATE MÃ SẢN PHẨM
# =========================================================

def clean_and_validate_products(products):
    result = []
    pattern = r"^P\d{3}$"

    for product in products:
        code = product["product_code"].strip().upper()

        if re.fullmatch(pattern, code):
            new_product = product.copy()
            new_product["product_code"] = code
            result.append(new_product)

    return result


# =========================================================
# PHẦN 1.2 - BINARY SEARCH
# Danh sách phải được sắp xếp tăng dần theo product_code
# =========================================================

def binary_search_product(products, target_code):
    target_code = target_code.strip().upper()

    left = 0
    right = len(products) - 1

    while left <= right:
        mid = (left + right) // 2
        current_code = products[mid]["product_code"]

        if current_code == target_code:
            return products[mid]

        if current_code < target_code:
            left = mid + 1
        else:
            right = mid - 1

    return None


# =========================================================
# PHẦN 1.3 - MERGE SORT GIẢM DẦN THEO PRICE
# Không sử dụng sort() hoặc sorted()
# =========================================================

def sort_products_by_price_desc(products):
    if len(products) <= 1:
        return products

    mid = len(products) // 2

    left = sort_products_by_price_desc(products[:mid])
    right = sort_products_by_price_desc(products[mid:])

    return merge_by_price_desc(left, right)


def merge_by_price_desc(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i]["price"] >= right[j]["price"]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j += 1

    return result


# =========================================================
# PHẦN 1.4 - THỐNG KÊ ĐƠN HÀNG
# =========================================================

def analyze_order_stats(orders):
    total_revenue = 0
    max_order = None

    for order in orders:
        if order["status"] == "COMPLETED":
            total_revenue += order["amount"]

        if max_order is None or order["amount"] > max_order["amount"]:
            max_order = order

    return {
        "total_revenue": total_revenue,
        "max_order": max_order
    }


# =========================================================
# TEST DỮ LIỆU ĐỀ BÀI
# Chạy: python python_core.py
# =========================================================

if __name__ == "__main__":
    raw_products = [
        {
            "product_code": "P301",
            "name": "Laptop Dell XPS",
            "price": 25000000,
            "stock": 10,
            "status": "available"
        },
        {
            "product_code": " p101 ",
            "name": "Chuột Logitech",
            "price": 500000,
            "stock": 50,
            "status": "available"
        },
        {
            "product_code": "P202",
            "name": "Màn hình LG 27",
            "price": 6000000,
            "stock": 0,
            "status": "out_of_stock"
        },
        {
            "product_code": "P102",
            "name": "Bàn phím Cơ",
            "price": 1200000,
            "stock": 15,
            "status": "available"
        },
        {
            "product_code": "P302",
            "name": "Tai nghe Sony",
            "price": 3500000,
            "stock": 8,
            "status": "available"
        }
    ]

    raw_orders = [
        {
            "order_code": "ORD001",
            "customer": "Nguyễn Văn A",
            "amount": 15000000,
            "status": "COMPLETED"
        },
        {
            "order_code": "ORD002",
            "customer": "Trần Thị B",
            "amount": 2500000,
            "status": "COMPLETED"
        },
        {
            "order_code": "ORD003",
            "customer": "Lê Văn C",
            "amount": 8000000,
            "status": "PENDING"
        },
        {
            "order_code": "ORD004",
            "customer": "Phạm Văn D",
            "amount": 45000000,
            "status": "COMPLETED"
        }
    ]

    cleaned = clean_and_validate_products(raw_products)
    print("1.1 CLEAN:")
    print(cleaned)

    # Binary Search cần danh sách tăng dần theo product_code.
    products_by_code = cleaned.copy()
    for i in range(len(products_by_code)):
        for j in range(0, len(products_by_code) - i - 1):
            if products_by_code[j]["product_code"] > products_by_code[j + 1]["product_code"]:
                products_by_code[j], products_by_code[j + 1] = (
                    products_by_code[j + 1],
                    products_by_code[j]
                )

    print("\n1.2 BINARY SEARCH P301:")
    print(binary_search_product(products_by_code, "P301"))

    print("\n1.3 MERGE SORT PRICE DESC:")
    print(sort_products_by_price_desc(cleaned))

    print("\n1.4 ORDER STATS:")
    print(analyze_order_stats(raw_orders))
