import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "super-secret-key-telco")

    MYSQL_USER = os.environ.get("MYSQL_USER", "telco_admin")
    MYSQL_PASSWORD = os.environ.get("MYSQL_PASSWORD", "TelcoPass123!")
    MYSQL_HOST = os.environ.get("MYSQL_HOST", "localhost")  # di Docker nanti = "db"
    MYSQL_DB = os.environ.get("MYSQL_DB", "telco_db")

    SQLALCHEMY_DATABASE_URI = (
        f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}/{MYSQL_DB}"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
