# app/main/__init__.py
# --------------------------------
# Package untuk halaman publik:
# - Home
# - About
# - Produk
# - FAQ
# --------------------------------

from flask import Blueprint

main_bp = Blueprint(
    "main",              # nama blueprint (dipakai di url_for: url_for("main.home"))
    __name__,
    url_prefix="",       # root ("/")
    template_folder="../templates/main",
)

from . import routes  # noqa: E402,F401  -> import routes setelah main_bp didefinisikan
