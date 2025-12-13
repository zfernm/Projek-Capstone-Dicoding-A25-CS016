# app/user/routes.py
# --------------------------------
# Route untuk:
# - Dashboard user
# - Topup saldo
# - Pembelian produk
# - Riwayat transaksi
# --------------------------------

from flask import (
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session,
)
from flask_login import login_required, current_user

from app.extensions import db
from app.models import Product, Transaction
from app.ml import get_ai_recommended_product_ids
from app import model
from . import user_bp


# Helper: pastikan ini user biasa, bukan admin
def _ensure_not_admin():
    if session.get("is_admin"):
        flash("Anda login sebagai admin. Gunakan dashboard admin.", "warning")
        return redirect(url_for("admin.dashboard"))
    return None


# ==========================
# DASHBOARD USER
# ==========================

@user_bp.route("/dashboard")
@login_required
def dashboard():
    """
    Dashboard user:
    - Tampilkan nama, email, saldo
    - Riwayat transaksi
    - (Opsional) list produk + rekomendasi AI
    """
    # Cegah admin pakai dashboard user
    resp = _ensure_not_admin()
    if resp:
        return resp

    # Ambil semua transaksi user
    transactions = (
        Transaction.query
        .filter_by(user_id=current_user.id)
        .order_by(Transaction.timestamp.desc())
        .all()
    )

    # Ambil semua produk aktif (misalnya untuk tampil di dashboard sebagai rekomendasi)
    products = Product.query.filter_by(is_active=True).all()

    recommended_ids = get_ai_recommended_product_ids(model, current_user, products)

    return render_template(
        "user/dashboard.html",
        user=current_user,
        transactions=transactions,
        products=products,
        recommended_ids=recommended_ids,
    )


# ==========================
# TOPUP SALDO
# ==========================

@user_bp.route("/topup", methods=["GET", "POST"])
@login_required
def topup():
    """
    Halaman & aksi topup saldo user.
    - GET  -> tampilkan form input saldo
    - POST -> proses penambahan saldo + catat transaksi
    """
    resp = _ensure_not_admin()
    if resp:
        return resp

    if request.method == "POST":
        amount_str = request.form.get("amount")

        if not amount_str:
            flash("Nominal topup harus diisi.", "danger")
            return render_template("user/topup.html")

        try:
            amount = float(amount_str)
        except ValueError:
            flash("Nominal topup harus berupa angka.", "danger")
            return render_template("user/topup.html")

        if amount <= 0:
            flash("Nominal topup harus lebih dari 0.", "danger")
            return render_template("user/topup.html")

        # Tambah saldo user
        current_user.balance = (current_user.balance or 0) + amount

        # Catat transaksi
        trx = Transaction(
            user_id=current_user.id,
            type="topup",
            product_id=None,
            amount=amount,
        )
        db.session.add(trx)
        db.session.commit()

        flash(f"Topup berhasil sebesar Rp {amount:,.0f}.", "success")
        return redirect(url_for("user.dashboard"))

    # GET
    return render_template("user/topup.html")


# ==========================
# PEMBELIAN PRODUK
# ==========================

@user_bp.route("/buy/<int:product_id>", methods=["POST"])
@login_required
def buy_product(product_id):
    """
    Aksi pembelian produk:
    - Cek produk aktif
    - Cek saldo cukup
    - Kurangi saldo
    - Simpan transaksi
    - Redirect ke dashboard user
    """
    resp = _ensure_not_admin()
    if resp:
        return resp

    product = Product.query.filter_by(id=product_id, is_active=True).first()

    if not product:
        flash("Produk tidak ditemukan atau tidak aktif.", "danger")
        return redirect(url_for("main.products"))

    # Cek saldo cukup
    if (current_user.balance or 0) < product.price:
        flash("Saldo Anda tidak mencukupi. Silakan topup terlebih dahulu.", "warning")
        return redirect(url_for("user.topup"))

    # Kurangi saldo
    current_user.balance -= product.price

    # Catat transaksi pembelian
    trx = Transaction(
        user_id=current_user.id,
        type="purchase",
        product_id=product.id,
        amount=product.price,
    )
    db.session.add(trx)
    db.session.commit()

    flash(f"Berhasil membeli {product.name} seharga Rp {product.price:,.0f}.", "success")
    return redirect(url_for("user.dashboard"))


# ==========================
# RIWAYAT TRANSAKSI (opsional terpisah)
# ==========================

@user_bp.route("/transactions")
@login_required
def transactions():
    """
    Halaman khusus untuk menampilkan riwayat transaksi user.
    (Jika kamu ingin pisah dari dashboard)
    """
    resp = _ensure_not_admin()
    if resp:
        return resp

    transactions = (
        Transaction.query
        .filter_by(user_id=current_user.id)
        .order_by(Transaction.timestamp.desc())
        .all()
    )
    return render_template(
        "user/transactions.html",
        transactions=transactions,
    )
