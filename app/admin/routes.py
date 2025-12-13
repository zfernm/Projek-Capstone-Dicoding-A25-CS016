# app/admin/routes.py
# --------------------------------
# Route untuk:
# - Dashboard admin
# - Kelola produk (CRUD)
# - Lihat semua transaksi
# --------------------------------

from functools import wraps

from flask import (
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session,
)

from app.extensions import db
from app.models import User, Product, Transaction
from . import admin_bp


# ==========================
# Decorator: admin_required
# ==========================

def admin_required(view_func):
    """
    Decorator sederhana untuk memastikan:
    - Hanya admin (session["is_admin"] == True) yang bisa akses route.
    - Kalau bukan admin -> redirect ke home + pesan error.
    """
    @wraps(view_func)
    def wrapped_view(*args, **kwargs):
        if not session.get("is_admin"):
            flash("Akses ditolak. Anda harus login sebagai admin.", "danger")
            return redirect(url_for("auth.login_admin"))
        return view_func(*args, **kwargs)
    return wrapped_view


# ==========================
# DASHBOARD ADMIN
# ==========================

@admin_bp.route("/dashboard")
@admin_required
def dashboard():
    """
    Dashboard admin:
    - Total user terdaftar
    - Total produk aktif
    - (Opsional) total transaksi
    """
    total_users = User.query.count()
    total_products_active = Product.query.filter_by(is_active=True).count()
    total_transactions = Transaction.query.count()

    return render_template(
        "admin/dashboard.html",
        total_users=total_users,
        total_products_active=total_products_active,
        total_transactions=total_transactions,
    )


# ==========================
# KELOLA PRODUK (LIST + CREATE)
# ==========================

@admin_bp.route("/products", methods=["GET", "POST"])
@admin_required
def manage_products():
    """
    Kelola produk:
    - GET  -> tampilkan semua produk + form tambah produk
    - POST -> buat produk baru
    """
    if request.method == "POST":
        name = request.form.get("name")
        category = request.form.get("category")
        price_str = request.form.get("price")
        description = request.form.get("description")
        is_active_str = request.form.get("is_active")

        # Validasi basic
        if not all([name, category, price_str]):
            flash("Nama, kategori, dan harga wajib diisi.", "danger")
        else:
            try:
                price = float(price_str)
            except ValueError:
                flash("Harga harus berupa angka.", "danger")
            else:
                is_active = True if is_active_str == "on" else False

                product = Product(
                    name=name,
                    category=category,
                    price=price,
                    description=description,
                    is_active=is_active,
                )
                db.session.add(product)
                db.session.commit()

                flash("Produk baru berhasil ditambahkan.", "success")
                return redirect(url_for("admin.manage_products"))

    products = Product.query.order_by(Product.id.asc()).all()
    return render_template("admin/products_crud.html", products=products)


# ==========================
# EDIT PRODUK
# ==========================

@admin_bp.route("/products/<int:product_id>/edit", methods=["GET", "POST"])
@admin_required
def edit_product(product_id):
    """
    Edit produk:
    - GET  -> tampilkan form edit dengan data produk
    - POST -> update data produk
    """
    product = Product.query.get_or_404(product_id)

    if request.method == "POST":
        name = request.form.get("name")
        category = request.form.get("category")
        price_str = request.form.get("price")
        description = request.form.get("description")
        is_active_str = request.form.get("is_active")

        if not all([name, category, price_str]):
            flash("Nama, kategori, dan harga wajib diisi.", "danger")
            return render_template("admin/edit_product.html", product=product)

        try:
            price = float(price_str)
        except ValueError:
            flash("Harga harus berupa angka.", "danger")
            return render_template("admin/edit_product.html", product=product)

        product.name = name
        product.category = category
        product.price = price
        product.description = description
        product.is_active = True if is_active_str == "on" else False

        db.session.commit()
        flash("Produk berhasil diperbarui.", "success")
        return redirect(url_for("admin.manage_products"))

    return render_template("admin/edit_product.html", product=product)


# ==========================
# HAPUS / NONAKTIFKAN PRODUK
# ==========================

@admin_bp.route("/products/<int:product_id>/delete", methods=["POST"])
@admin_required
def delete_product(product_id):
    """
    Hapus produk:
    - Di sini kita akan 'soft delete' dengan mengubah is_active = False
      agar riwayat transaksi tetap konsisten.
    """
    product = Product.query.get_or_404(product_id)

    product.is_active = False
    db.session.commit()

    flash("Produk berhasil dinonaktifkan.", "info")
    return redirect(url_for("admin.manage_products"))


# ==========================
# SEMUA TRANSAKSI
# ==========================

@admin_bp.route("/transactions")
@admin_required
def all_transactions():
    """
    Halaman untuk melihat semua transaksi:
    - Topup saldo
    - Pembelian paket
    """
    transactions = (
        Transaction.query
        .order_by(Transaction.timestamp.desc())
        .all()
    )

    return render_template(
        "admin/transactions.html",
        transactions=transactions,
    )
