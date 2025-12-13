Siap 😎
Ini aku bikinin **`README.md` versi rapi, profesional, dan cocok buat GitHub / portfolio**, sudah disesuaikan sama **project TelcoAI kamu + Docker + ML**.
Tinggal **copy–paste** aja ke `readme.md`.

---

````md
# 🚀 TelcoAI – Website Telco dengan Rekomendasi AI (Flask + Machine Learning)

TelcoAI adalah aplikasi web Telco berbasis **Python Flask** yang terintegrasi dengan **Machine Learning** untuk memberikan **rekomendasi paket otomatis** berdasarkan profil user seperti *device brand* dan *monthly spend*.

Project ini dikembangkan sebagai **Capstone Project** dan sudah mendukung:
- User & Admin dashboard
- Pembelian produk
- Topup saldo
- Riwayat transaksi
- Rekomendasi produk berbasis AI
- Deployment menggunakan **Docker & Docker Compose**

---

## 📌 Repository

Clone repository ini:

```bash
git clone https://github.com/zfernm/Projek-Capstone-Dicoding-A25-CS016
cd Projek-Capstone-Dicoding-A25-CS016
````

---

## 🧱 Tech Stack

### Backend & Web

* Python 3.10
* Flask
* Flask-SQLAlchemy
* Flask-Login
* Jinja2 (Template Engine)

### Database

* MySQL 8
* SQLAlchemy ORM

### Machine Learning

* scikit-learn
* RandomForestClassifier
* SMOTE (imbalanced-learn)
* joblib (model persistence)

### DevOps

* Docker
* Docker Compose

---

## 🧠 Machine Learning Overview

Model Machine Learning dilatih menggunakan dataset perilaku pelanggan Telco, lalu disimpan sebagai file:

```
telco_model.joblib
```

Model ini:

* Di-load saat aplikasi Flask dijalankan
* Digunakan untuk memberikan **rekomendasi produk AI**
* Tidak perlu retraining ulang saat aplikasi berjalan

Integrasi ML dilakukan **secara internal (monolith)** karena web app dan ML sama-sama berbasis Python.

---

## 📂 Struktur Project (Ringkas)

```text
project_telco/
├── app/
│   ├── admin/        # Dashboard admin
│   ├── auth/         # Login & register
│   ├── main/         # Landing page
│   ├── user/         # Dashboard user
│   ├── models.py     # Model database
│   ├── ml.py         # Logic ML & rekomendasi
│   └── extensions.py
├── templates/
├── static/
├── app.py
├── config.py
├── telco_model.joblib
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

---

## ⚙️ Setup Menggunakan Docker (Recommended)

### 1️⃣ Install Docker

Ubuntu:

```bash
sudo apt update
sudo apt install -y docker.io
sudo systemctl enable docker
sudo systemctl start docker
```

Cek instalasi:

```bash
docker --version
docker compose version
```

---

### 2️⃣ Build & Jalankan Aplikasi

Di root project:

```bash
docker compose up -d
```

Tunggu sampai semua container berjalan.

---

### 3️⃣ Cek Container

```bash
docker ps
```

Output yang diharapkan:

* `telco_web` → Flask App
* `telco_db` → MySQL Database

---

### 4️⃣ Akses Aplikasi

Buka browser:

```text
http://<IP_SERVER>:5000
```

Contoh:

```text
http://localhost:5000
```

atau jika via VPS:

```text
http://xxx.xxx.xxx.xxx:5000
```

---

### 5️⃣ Perintah Docker Berguna

```bash
# Melihat image
docker images

# Stop semua container
docker compose down

# Lihat log aplikasi
docker logs telco_web

# Masuk ke container web
docker exec -it telco_web bash
```

---

## 👤 Fitur User

* Register user:

  * Nama lengkap
  * Email
  * Device brand (Apple, Vivo, Xiaomi, dll)
  * Monthly spend
* Login user
* Dashboard user
* Topup saldo
* Beli paket Telco
* Riwayat transaksi
* Label **“Rekomendasi AI”** pada produk tertentu
* Logout

---

## 🛠️ Fitur Admin

* Login admin (hardcoded)
* Dashboard admin:

  * Total user
  * Total produk aktif
* Kelola produk (CRUD)
* Lihat semua transaksi user
* Logout admin

---

## 🔐 Akun Admin (Default)

```text
Username: admin1234
Password: admin1234
```

---

## 📊 Database

Database menggunakan **MySQL** yang dijalankan di dalam Docker container.

Tabel utama:

* `users`
* `products`
* `transactions`

---


Tinggal bilang aja: **“bang, lanjut upgrade README”** 😎🔥
```
