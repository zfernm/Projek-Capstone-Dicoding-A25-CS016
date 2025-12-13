Langsung aja ya, aku buatin versi yang **rapi, terstruktur, dan nggak kebanyakan cabang** biar gampang diikuti 👇

---

## 📁 Struktur Direktori Final yang Rapi

Anggap nama project kamu: `telco_flask/`

```bash
telco_flask/
├── app.py
├── config.py
├── requirements.txt
├── telco_model.joblib
├── capstone_smote_only.py        # arsip training ML (opsional)
├── sql/
│   └── seed_data.sql             # opsional: isi sample data / 20 user
└── app/
    ├── __init__.py
    ├── extensions.py             # db, login_manager, dll
    ├── models.py                 # semua model database
    ├── ml.py                     # load model ML + fungsi rekomendasi
    │
    ├── auth/                     # urusan login & register
    │   ├── __init__.py
    │   └── routes.py
    │
    ├── main/                     # landing page: home, about, produk, FAQ
    │   ├── __init__.py
    │   └── routes.py
    │
    ├── user/                     # dashboard user
    │   ├── __init__.py
    │   └── routes.py
    │
    ├── admin/                    # dashboard admin
    │   ├── __init__.py
    │   └── routes.py
    │
    ├── templates/
    │   ├── base.html             # layout utama
    │   ├── navbar.html           # partial navbar
    │   │
    │   ├── main/
    │   │   ├── home.html
    │   │   ├── about.html
    │   │   ├── products.html
    │   │   └── faq.html
    │   │
    │   ├── auth/
    │   │   ├── login_user.html
    │   │   ├── register_user.html
    │   │   └── login_admin.html
    │   │
    │   ├── user/
    │   │   └── dashboard.html
    │   │
    │   └── admin/
    │       ├── dashboard.html
    │       ├── products_crud.html
    │       └── transactions.html
    │
    └── static/
        ├── css/
        │   └── style.css
        ├── js/
        │   └── main.js
        └── img/
            └── logo.png
```

---

## 🧱 Penjelasan Singkat per Bagian

### 🔹 Root Project (`telco_flask/`)

* **`app.py`**
  File utama yang kamu jalankan:

  ```bash
  python app.py
  ```

  Isinya biasanya:

  ```python
  from app import create_app

  app = create_app()

  if __name__ == "__main__":
      app.run(debug=True)
  ```

* **`config.py`**
  Konfigurasi aplikasi + MySQL:

  ```python
  class Config:
      SECRET_KEY = "rahasia_telco"
      SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:password@localhost/telco_db"
      SQLALCHEMY_TRACK_MODIFICATIONS = False
  ```

  > Nama `telco_db` bebas kamu ganti.

* **`requirements.txt`**
  List library:

  ```txt
  Flask
  Flask-SQLAlchemy
  Flask-Login
  PyMySQL
  joblib
  scikit-learn
  imbalanced-learn
  ```

* **`telco_model.joblib`**
  File model machine learning yang sudah dilatih.

* **`capstone_smote_only.py`**
  Script training ML yang kamu buat di Colab (boleh cuma arsip).

* **`sql/seed_data.sql`** (opsional)
  Bisa dipakai untuk:

  * Insert 20 sample user
  * Insert sample produk

---

### 🔹 Folder `app/` – Isi Utama Aplikasi Flask

* **`__init__.py`**
  Factory untuk bikin app + register blueprint:

  * load config
  * init db
  * init login_manager
  * load model ML
  * register blueprint: `auth`, `main`, `user`, `admin`

* **`extensions.py`**
  Supaya rapi, semua ekstensi di sini:

  ```python
  from flask_sqlalchemy import SQLAlchemy
  from flask_login import LoginManager

  db = SQLAlchemy()
  login_manager = LoginManager()
  login_manager.login_view = "auth.login_user"
  ```

* **`models.py`**
  Semua tabel MySQL:

  * `User` (full_name, email, device_brand, monthly_spend, password_hash, balance)
  * `Product` (nama paket, kategori, harga, dst.)
  * `Transaction` (topup & pembelian paket)

* **`ml.py`**

  * Fungsi `load_model()` → load `telco_model.joblib`
  * Fungsi `get_recommended_products(...)` → logika rekomendasi AI untuk user (misal pilih produk harga ≤ monthly_spend, nanti bisa di-improve pakai prediksi model).

---

### 🔹 Folder Blueprint

#### 1️⃣ `app/auth/`

* `routes.py`:

  * Register user (`/auth/register`)
  * Login user (`/auth/login`)
  * Login admin (`/auth/login-admin`) → pakai:

    ```python
    def verify_admin(username, password):
        return username == "admin1234" and password == "admin1234"
    ```
  * Logout

#### 2️⃣ `app/main/`

* `routes.py`:

  * `/` → Home
  * `/about`
  * `/products` → daftar paket + tombol “Beli Sekarang”
  * `/faq`

#### 3️⃣ `app/user/`

* `routes.py`:

  * `/user/dashboard`

    * tampilkan: nama, email, saldo, riwayat transaksi, rekomendasi AI
  * `/user/topup` → isi saldo
  * `/user/buy/<product_id>` → beli paket (cek saldo, simpan transaksi)

#### 4️⃣ `app/admin/`

* `routes.py`:

  * `/admin/dashboard` → total user, total produk aktif
  * `/admin/products` → kelola produk (CRUD)
  * `/admin/transactions` → semua transaksi user

---

### 🔹 Templates (`app/templates/`)

* **`base.html`**
  Layout utama: include CSS, navbar, block content.

* **`navbar.html`**
  Partial:

  * Home, About, Produk, FAQ
  * Topup (kalau user login)
  * Login/Register atau Dashboard/Logout (tergantung status login)

* **`main/*.html`**

  * `home.html` → tagline, informasi telco.
  * `about.html` → profil singkat, visi, misi, nilai.
  * `products.html` → list paket, tombol “Beli Sekarang”, badge “Rekomendasi AI”.
  * `faq.html` → daftar pertanyaan.

* **`auth/*.html`**

  * `register_user.html` → form: nama, email, device_brand, monthly_spend, password.
  * `login_user.html` → form: email + password.
  * `login_admin.html` → form: username + password.

* **`user/dashboard.html`**

  * Sidebar (Dashboard, Topup, Riwayat, Logout)
  * Isi: nama user, email, saldo, riwayat transaksi, rekomendasi paket.

* **`admin/*.html`**

  * `dashboard.html` → total user, total produk aktif.
  * `products_crud.html` → form + tabel edit produk.
  * `transactions.html` → semua transaksi user.

---

### 🔹 Static (`app/static/`)

* **`css/style.css`** → styling tambahan (di luar Bootstrap, kalau pakai).
* **`js/main.js`** → JS kecil (misal alert, konfirmasi, dll).
* **`img/logo.png`** → logo telco.

---

## 🎯 Urutan Buat File (biar nggak bingung)

Kalau kamu mau ngerjain step-by-step, saran urutannya:

1. `requirements.txt`
2. `config.py`
3. `app/` folder:

   * `__init__.py`
   * `extensions.py`
   * `models.py`
   * `ml.py`
4. `app.py`
5. Buat blueprint minimal:

   * `app/main/__init__.py` + `routes.py`
   * `app/auth/__init__.py` + `routes.py`
6. `templates/base.html`, `templates/navbar.html`, `templates/main/home.html`
7. Tes: app bisa jalan, home page tampil.
8. Baru lanjut:

   * register & login user
   * login admin
   * dashboard user
   * dashboard admin
   * topup & beli paket
   * integrasi rekomendasi AI

---

Kalau kamu mau, di next reply aku bisa bantu **isi contoh isi file paling penting** (misalnya: `app.py`, `app/__init__.py`, `extensions.py`, `models.py`) supaya kamu tinggal copy–paste & sesuaikan 👍
