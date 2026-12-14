from datetime import datetime
from tinydb import TinyDB, Query
from flask import current_app


def get_products_table():
    db = TinyDB(current_app.config["TINYDB_PATH"], ensure_ascii=False, indent=2)
    return db, db.table("products")


def seed_initial_products():
    db, table = get_products_table()
    try:
        if len(table) == 0:
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            initial = [
                {
                    "id": 1,
                    "name": "Laptop",
                    "price": 1200.00,
                    "category": "laptops",
                    "quantity": 5,
                    "content": "Потужний ноутбук з процесором Intel Core i7, 16 ГБ оперативної пам'яті та SSD на 512 ГБ.",
                    "image": None,
                    "created_at": now
                },
                {
                    "id": 2,
                    "name": "Phone",
                    "price": 800.00,
                    "category": "smartphones",
                    "quantity": 12,
                    "content": "Смартфон із 6.5-дюймовим OLED-дисплеєм, подвійною камерою та акумулятором на 5000 мА·год.",
                    "image": None,
                    "created_at": now
                },
                {
                    "id": 3,
                    "name": "PC",
                    "price": 1800.00,
                    "category": "desktops",
                    "quantity": 3,
                    "content": "Настільний комп'ютер для ігор або роботи з графікою: RTX 4070, 32 ГБ RAM, 1 ТБ SSD.",
                    "image": None,
                    "created_at": now
                }
            ]
            table.insert_multiple(initial)
    finally:
        db.close()


def get_all_products():
    seed_initial_products()
    db, table = get_products_table()
    try:
        items = table.all()
        return sorted(items, key=lambda x: x.get("id", 0))
    finally:
        db.close()


def get_product_by_id(product_id):
    seed_initial_products()
    db, table = get_products_table()
    try:
        ProductQuery = Query()
        return table.get(ProductQuery.id == product_id)
    finally:
        db.close()


def create_product(data):
    seed_initial_products()
    db, table = get_products_table()
    try:
        existing = table.all()
        next_id = max((item.get("id", 0) for item in existing), default=0) + 1
        record = {
            "id": next_id,
            "name": data["name"],
            "content": data["content"],
            "price": round(float(data["price"]), 2),
            "category": data["category"],
            "quantity": int(data["quantity"]),
            "image": data.get("image"),
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        table.insert(record)
        return record
    finally:
        db.close()


def update_product(product_id, data):
    db, table = get_products_table()
    try:
        ProductQuery = Query()
        updated_fields = {
            "name": data["name"],
            "content": data["content"],
            "price": round(float(data["price"]), 2),
            "category": data["category"],
            "quantity": int(data["quantity"]),
            "image": data.get("image")
        }
        table.update(updated_fields, ProductQuery.id == product_id)
        return table.get(ProductQuery.id == product_id)
    finally:
        db.close()


def delete_product(product_id):
    db, table = get_products_table()
    try:
        ProductQuery = Query()
        removed = table.remove(ProductQuery.id == product_id)
        return len(removed) > 0
    finally:
        db.close()
