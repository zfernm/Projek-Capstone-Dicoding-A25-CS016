# app.py

from app import create_app

# panggil factory untuk membuat instance Flask
app = create_app()

if __name__ == "__main__":
    # host=0.0.0.0 supaya bisa diakses dari luar VM (misal dari browser di macOS)
    # port bisa kamu ganti kalau mau, default 5000
    app.run(host="0.0.0.0", port=5000, debug=True)
