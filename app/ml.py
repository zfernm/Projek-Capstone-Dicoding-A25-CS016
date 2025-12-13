# app/ml.py
# ---------------------------------------------
# Modul untuk:
# - Load model Machine Learning (telco_model.joblib)
# - Fungsi rekomendasi produk berbasis AI / logika bisnis
# ---------------------------------------------

import os
import joblib
from typing import List, Optional

# Optional: hanya untuk type hint, tidak memicu circular import
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .models import User, Product


# Nama file model di root project (selevel dengan app.py)
MODEL_FILENAME = "telco_model.joblib"


def load_model():
    """
    Load model ML dari file telco_model.joblib.
    Dipanggil sekali di app/__init__.py dan disimpan sebagai global 'model'.

    Return:
        model (object) atau None jika gagal.
    """
    # path root project = directory di atas folder 'app'
    base_dir = os.path.dirname(os.path.dirname(__file__))
    model_path = os.path.join(base_dir, MODEL_FILENAME)

    if not os.path.exists(model_path):
        print(f"[ML] WARNING: Model file not found at: {model_path}")
        return None

    try:
        model = joblib.load(model_path)
        print(f"[ML] Loaded model from: {model_path}")
        return model
    except Exception as e:
        print(f"[ML] ERROR loading model: {e}")
        return None


def get_ai_recommended_product_ids(
    model,
    user: "User",
    products: List["Product"],
    max_recommendations: int = 5,
) -> List[int]:
    """
    Menghasilkan list product_id yang direkomendasikan untuk user.

    Untuk sekarang:
    - Logika sederhana sesuai requirement kamu:
      "Jika monthly_spend = 500.000, rekomendasikan paket dengan harga di bawah/ngepas 500.000"
    - Kita juga sort dari harga tertinggi yang masih terjangkau (biar lebih 'pantas' dengan budget).
    - Nanti bisa di-upgrade pakai prediksi 'model' jika kamu mau mapping fitur lengkap.

    Args:
        model: objek ML yang sudah di-load (boleh None, saat ini belum dipakai).
        user: instance User (punya monthly_spend, device_brand, dll.)
        products: list Product aktif.
        max_recommendations: maksimal jumlah produk yang dikasih label "Rekomendasi AI".

    Returns:
        List[int]: daftar product.id yang direkomendasikan.
    """
    if not products or user is None:
        return []

    # 1. Filter produk yang harganya <= monthly_spend user
    affordable_products = [p for p in products if p.price <= float(user.monthly_spend)]

    # 2. Urutkan dari harga tertinggi ke terendah (masih dalam kemampuan user)
    affordable_products.sort(key=lambda p: p.price, reverse=True)

    # 3. Batasi jumlah rekomendasi
    recommended = affordable_products[:max_recommendations]

    # 4. Return list id produk
    return [p.id for p in recommended]


# OPTIONAL: kalau nanti mau beneran pakai fitur ML dari dataset
# kamu bisa bikin helper seperti ini dan mapping kolomnya:
#
# def build_feature_vector_from_user(user: "User") -> "pd.DataFrame":
#     """
#     Contoh placeholder:
#     Bangun fitur sesuai dengan yang dipakai saat training (capstone_smote_only.py).
#     Misalnya:
#       - monthly_spend
#       - device_brand (hasil encoding)
#       - lama berlangganan, dll.
#     """
#     pass
#
# lalu di get_ai_recommended_product_ids, kamu bisa:
#   X = build_feature_vector_from_user(user)
#   pred = model.predict(X)
#   ... mapping pred ke kategori paket apa, dll.
