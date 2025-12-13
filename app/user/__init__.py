# app/user/__init__.py
# --------------------------------
# Package untuk fitur:
# - Dashboard user
# - Topup saldo
# - Pembelian produk
# - Riwayat transaksi
# --------------------------------

from flask import Blueprint

user_bp = Blueprint(
    "user",                # nama blueprint (dipakai di url_for: url_for("user.dashboard"))
    __name__,
    url_prefix="/user",    # semua route -> diawali /user/...
    template_folder="../templates/user",
)

from . import routes  # noqa: E402,F401  -> import routes setelah user_bp dibuat
