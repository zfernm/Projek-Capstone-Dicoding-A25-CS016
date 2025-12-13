# app/extensions.py
# -------------------------
# Di sini kita inisialisasi semua "extensions" Flask
# seperti SQLAlchemy dan Flask-Login.
# Nanti dipakai di app/__init__.py dan file lain.

from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

# Inisialisasi objek, belum terhubung ke app
db = SQLAlchemy()
login_manager = LoginManager()
