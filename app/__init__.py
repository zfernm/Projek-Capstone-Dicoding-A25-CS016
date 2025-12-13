# app/__init__.py

from flask import Flask
from config import Config
from .extensions import db, login_manager
from .ml import load_model

# global variable untuk menyimpan model ML yang sudah di-load
model = None


def create_app(config_class=Config):
    """
    Application factory pattern:
    - inisialisasi Flask
    - konfigurasi app
    - init database & login manager
    - load model ML
    - register blueprint
    """
    global model

    app = Flask(__name__)
    app.config.from_object(config_class)

    # Inisialisasi extensions
    db.init_app(app)
    login_manager.init_app(app)

    # Import models di dalam app context supaya dikenali oleh SQLAlchemy
    with app.app_context():
        from .models import User  # noqa: F401
        db.create_all()  # membuat semua tabel kalau belum ada

    # Setup Flask-Login
    from .models import User

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    login_manager.login_view = "auth.login_user"
    login_manager.login_message_category = "info"

    # Load model ML (telco_model.joblib)
    model = load_model()

    # Register blueprints
    from .auth.routes import auth_bp
    from .main.routes import main_bp
    from .user.routes import user_bp
    from .admin.routes import admin_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(admin_bp)

    return app
