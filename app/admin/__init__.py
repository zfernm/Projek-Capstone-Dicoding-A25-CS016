# app/admin/__init__.py
# --------------------------------
# Package untuk fitur Admin:
# - Dashboard admin
# - Kelola produk (CRUD)
# - Lihat semua transaksi
# --------------------------------

from flask import Blueprint

admin_bp = Blueprint(
    "admin",                 # nama blueprint (url_for("admin.dashboard"), dll)
    __name__,
    url_prefix="/admin",     # semua route akan diawali /admin/...
    template_folder="../templates/admin",
)

from . import routes  # noqa: E402,F401  -> import routes setelah admin_bp dibuat
