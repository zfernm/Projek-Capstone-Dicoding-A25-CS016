# app/models.py
# ---------------------------------------------
# Semua model tabel database untuk aplikasi Telco
# ---------------------------------------------

from .extensions import db
from flask_login import UserMixin


# ============================================================
# USER MODEL
# ============================================================

class User(db.Model, UserMixin):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    device_brand = db.Column(db.String(50), nullable=False)
    monthly_spend = db.Column(db.Float, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    balance = db.Column(db.Float, default=0.0)

    # relationship ke transaksi
    transactions = db.relationship("Transaction", backref="user", lazy=True)

    def __repr__(self):
        return f"<User {self.full_name} ({self.email})>"


# ============================================================
# PRODUCT MODEL
# ============================================================

class Product(db.Model):
    __tablename__ = "products"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    category = db.Column(db.String(50), nullable=False)  # data, voice, sms, combo
    price = db.Column(db.Float, nullable=False)
    description = db.Column(db.Text)
    is_active = db.Column(db.Boolean, default=True)

    # relationship opsional ke Transaction
    transactions = db.relationship("Transaction", backref="product", lazy=True)

    def __repr__(self):
        return f"<Product {self.name} ({self.category})>"


# ============================================================
# TRANSACTION MODEL
# ============================================================

class Transaction(db.Model):
    __tablename__ = "transactions"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)

    # type transaksi: topup / purchase
    type = db.Column(db.String(20), nullable=False)

    # Jika transaksi adalah pembelian produk → ada product_id
    product_id = db.Column(db.Integer, db.ForeignKey("products.id"), nullable=True)

    amount = db.Column(db.Float, nullable=False)

    timestamp = db.Column(db.DateTime, server_default=db.func.now())

    def __repr__(self):
        return (
            f"<Transaction {self.id} User:{self.user_id} "
            f"Type:{self.type} Amount:{self.amount}>"
        )
