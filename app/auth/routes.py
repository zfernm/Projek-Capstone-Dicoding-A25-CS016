# app/auth/routes.py
# --------------------------------
# Route untuk:
# - Register user
# - Login user
# - Login admin
# - Logout
# --------------------------------

from flask import (
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session,
)
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import (
    login_user as login_user_fl,
    logout_user,
    login_required,
    current_user,
)

from app.extensions import db
from app.models import User
from . import auth_bp


# ==========================
# Fungsi verifikasi admin
# ==========================

def verify_admin(username: str, password: str) -> bool:
    """
    Login admin hardcoded sesuai permintaan:
    username: admin1234
    password: admin1234
    """
    return username == "admin1234" and password == "admin1234"


# ==========================
# REGISTER USER
# ==========================

@auth_bp.route("/register", methods=["GET", "POST"])
def register_user():
    """
    Register user baru:
    - Nama Lengkap
    - Alamat Email
    - Device Brand
    - Monthly Spend
    - Password
    """
    if request.method == "POST":
        full_name = request.form.get("full_name")
        email = request.form.get("email")
        device_brand = request.form.get("device_brand")
        monthly_spend = request.form.get("monthly_spend")
        password = request.form.get("password")

        # Validasi sederhana
        if not all([full_name, email, device_brand, monthly_spend, password]):
            flash("Semua field wajib diisi.", "danger")
            return render_template("auth/register_user.html")

        # Cek monthly_spend bisa dikonversi ke float
        try:
            monthly_spend_value = float(monthly_spend)
        except ValueError:
            flash("Monthly spend harus berupa angka.", "danger")
            return render_template("auth/register_user.html")

        # Cek email sudah dipakai atau belum
        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            flash("Email sudah terdaftar, silakan login.", "warning")
            return redirect(url_for("auth.login_user"))

        # Hash password
        password_hash = generate_password_hash(password)

        # Buat user baru
        new_user = User(
            full_name=full_name,
            email=email,
            device_brand=device_brand,
            monthly_spend=monthly_spend_value,
            password_hash=password_hash,
            balance=0.0,
        )

        db.session.add(new_user)
        db.session.commit()

        flash("Registrasi berhasil! Silakan login.", "success")
        return redirect(url_for("auth.login_user"))

    # GET -> tampilkan form
    return render_template("auth/register_user.html")


# ==========================
# LOGIN USER
# ==========================

@auth_bp.route("/login", methods=["GET", "POST"])
def login_user():
    """
    Login user menggunakan:
    - Email
    - Password
    """
    # Kalau sudah login sebagai user, redirect ke dashboard user
    if current_user.is_authenticated and not session.get("is_admin"):
        return redirect(url_for("user.dashboard"))

    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        if not email or not password:
            flash("Email dan password harus diisi.", "danger")
            return render_template("auth/login_user.html")

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password_hash, password):
            # login user pakai Flask-Login
            login_user_fl(user)
            session.pop("is_admin", None)  # pastikan tidak dianggap admin
            flash("Login user berhasil.", "success")
            return redirect(url_for("user.dashboard"))
        else:
            flash("Email atau password salah.", "danger")

    return render_template("auth/login_user.html")


# ==========================
# LOGIN ADMIN
# ==========================

@auth_bp.route("/login-admin", methods=["GET", "POST"])
def login_admin():
    """
    Login admin menggunakan:
    - username
    - password

    Hardcoded verifikasi:
    username == "admin1234"
    password == "admin1234"
    """
    # Kalau sudah login sebagai admin, redirect ke dashboard admin
    if session.get("is_admin"):
        return redirect(url_for("admin.dashboard"))

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if not username or not password:
            flash("Username dan password harus diisi.", "danger")
            return render_template("auth/login_admin.html")

        if verify_admin(username, password):
            session["is_admin"] = True
            flash("Login admin berhasil.", "success")
            return redirect(url_for("admin.dashboard"))
        else:
            flash("Username atau password admin salah.", "danger")

    return render_template("auth/login_admin.html")


# ==========================
# LOGOUT (USER & ADMIN)
# ==========================

@auth_bp.route("/logout")
def logout():
    """
    Logout:
    - Jika user login, lakukan logout_user()
    - Hapus flag admin di session
    """
    # logout user biasa (kalau ada)
    if current_user.is_authenticated:
        logout_user()

    # logout admin
    session.pop("is_admin", None)

    flash("Anda telah logout.", "info")
    return redirect(url_for("main.home"))
