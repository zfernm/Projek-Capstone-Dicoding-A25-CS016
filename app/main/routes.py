# app/main/routes.py
# --------------------------------
# Route untuk halaman publik:
# - Home
# - About
# - Produk
# - FAQ
# --------------------------------

from flask import (
    render_template,
    session,
)
from flask_login import current_user

from app.models import Product
from app.ml import get_ai_recommended_product_ids
from app import model
from . import main_bp


@main_bp.route("/")
def home():
    """
    Landing page utama:
    - Informasi singkat tentang Telco
    - CTA ke produk / login
    """
    return render_template("main/home.html")


@main_bp.route("/about")
def about():
    """
    Halaman tentang kami:
    - Profil singkat
    - Visi, Misi
    - Nilai-nilai perusahaan
    """
    return render_template("main/about.html")


@main_bp.route("/products")
def products():
    """
    Halaman daftar produk:
    - Menampilkan semua produk aktif
    - Jika user login (bukan admin):
        - Hitung rekomendasi AI
        - Produk tertentu diberi label "Rekomendasi AI"
    """
    products = Product.query.filter_by(is_active=True).all()

    recommended_ids = []
    # Jika user login sebagai user biasa (bukan admin)
    if current_user.is_authenticated and not session.get("is_admin"):
        recommended_ids = get_ai_recommended_product_ids(model, current_user, products)

    return render_template(
        "main/products.html",
        products=products,
        recommended_ids=recommended_ids,
    )


@main_bp.route("/faq")
def faq():
    """
    Halaman FAQ:
    - Pertanyaan yang sering diajukan
    """
    return render_template("main/faq.html")
