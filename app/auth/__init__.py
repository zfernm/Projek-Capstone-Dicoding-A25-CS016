# app/auth/__init__.py
# --------------------------------
# Package untuk fitur autentikasi:
# - Register user
# - Login user
# - Login admin
# --------------------------------

from flask import Blueprint

# Blueprint utama untuk auth
auth_bp = Blueprint(
    "auth",           # nama blueprint (dipakai di url_for: url_for("auth.login_user"))
    __name__,
    url_prefix="/auth",   # semua route di sini akan diawali /auth/...
    template_folder="../templates/auth",
)

from . import routes  # noqa: E402,F401  -> import routes di bawah setelah auth_bp dibuat
