import os
import uuid
from decimal import Decimal
from flask import render_template, redirect, url_for, flash, request, current_app, abort
from werkzeug.utils import secure_filename
from app.products import product_bp
from app.products.forms import ProductForm
from app.products.storage import (
    get_all_products,
    get_product_by_id,
    create_product,
    update_product,
    delete_product
)

CATEGORY_LABELS = {
    "laptops": "Ноутбуки",
    "smartphones": "Смартфони",
    "desktops": "Настільні ПК",
    "accessories": "Аксесуари"
}


def save_uploaded_image(file_storage):
    if not file_storage or not file_storage.filename:
        return None
    original = secure_filename(file_storage.filename)
    ext = original.rsplit(".", 1)[-1].lower() if "." in original else "png"
    unique_name = f"{uuid.uuid4().hex}.{ext}"
    upload_dir = current_app.config["UPLOAD_FOLDER"]
    os.makedirs(upload_dir, exist_ok=True)
    file_path = os.path.join(upload_dir, unique_name)
    file_storage.save(file_path)
    return f"uploads/{unique_name}"


def remove_uploaded_image(rel_path):
    if not rel_path:
        return
    filename = os.path.basename(rel_path)
    full_path = os.path.join(current_app.config["UPLOAD_FOLDER"], filename)
    if os.path.exists(full_path):
        os.remove(full_path)


@product_bp.route("", methods=["GET"])
@product_bp.route("/", methods=["GET"])
def list_products():
    items = get_all_products()
    return render_template(
        "products.html",
        title="Каталог товарів",
        products=items,
        categories=CATEGORY_LABELS
    )


@product_bp.route("/add", methods=["GET", "POST"])
def add_product():
    form = ProductForm()
    if request.method == "POST":
        if form.validate_on_submit():
            image_rel_path = save_uploaded_image(form.image.data)
            record = create_product({
                "name": form.name.data.strip(),
                "content": form.content.data.strip(),
                "price": form.price.data,
                "category": form.category.data,
                "quantity": form.quantity.data if form.quantity.data is not None else 0,
                "image": image_rel_path
            })
            flash(f"Товар «{record['name']}» успішно додано!", "success")
            return redirect(url_for("products.list_products"))
        else:
            flash("Не вдалося додати товар. Перевірте правильність заповнення полів.", "danger")

    return render_template("product_form.html", title="Додати товар", form=form, is_edit=False)


@product_bp.route("/<int:product_id>", methods=["GET"])
def product_detail(product_id):
    product = get_product_by_id(product_id)
    if not product:
        abort(404)
    return render_template(
        "detail_product.html",
        title=f"{product['name']} — Деталі товару",
        product=product,
        categories=CATEGORY_LABELS
    )


@product_bp.route("/<int:product_id>/edit", methods=["GET", "POST"])
def edit_product(product_id):
    product = get_product_by_id(product_id)
    if not product:
        abort(404)

    form = ProductForm()
    if request.method == "GET":
        form.name.data = product["name"]
        form.content.data = product["content"]
        form.price.data = Decimal(str(product["price"]))
        form.category.data = product.get("category", "laptops")
        form.quantity.data = product.get("quantity", 0)

    if request.method == "POST":
        if form.validate_on_submit():
            image_rel_path = product.get("image")
            if form.image.data and form.image.data.filename:
                new_image = save_uploaded_image(form.image.data)
                remove_uploaded_image(image_rel_path)
                image_rel_path = new_image

            update_product(product_id, {
                "name": form.name.data.strip(),
                "content": form.content.data.strip(),
                "price": form.price.data,
                "category": form.category.data,
                "quantity": form.quantity.data if form.quantity.data is not None else 0,
                "image": image_rel_path
            })
            flash(f"Товар «{form.name.data.strip()}» успішно оновлено!", "success")
            return redirect(url_for("products.product_detail", product_id=product_id))
        else:
            flash("Помилка оновлення товару. Перевірте введені дані.", "danger")

    return render_template(
        "product_form.html",
        title=f"Редагувати — {product['name']}",
        form=form,
        product=product,
        is_edit=True
    )


@product_bp.route("/<int:product_id>/delete", methods=["POST"])
def remove_product(product_id):
    product = get_product_by_id(product_id)
    if not product:
        abort(404)
    remove_uploaded_image(product.get("image"))
    delete_product(product_id)
    flash(f"Товар «{product['name']}» видалено.", "info")
    return redirect(url_for("products.list_products"))
