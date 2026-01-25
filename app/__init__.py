"""
Lead Generation Application - Flask App Factory
"""
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
import os
from pathlib import Path

db = SQLAlchemy()
login_manager = LoginManager()


def create_app():
    """Create and configure the Flask application."""
    app = Flask(__name__)

    # Get the base directory
    base_dir = Path(__file__).resolve().parent.parent

    # Ensure data directory exists
    data_dir = base_dir / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    # Database path
    db_path = data_dir / "leads.db"

    # Configuration
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "change-this-secret-key")
    app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"
    login_manager.login_message_category = "info"

    # Register blueprints
    from app.routes.dashboard import dashboard_bp
    from app.routes.auth import auth_bp
    from app.routes.api import api_bp

    app.register_blueprint(dashboard_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(api_bp, url_prefix="/api")

    # Create database tables
    with app.app_context():
        db.create_all()

        # Create default admin user if not exists
        from app.models.user import User
        from config.settings import DEFAULT_ADMIN

        admin = User.query.filter_by(username=DEFAULT_ADMIN["username"]).first()
        if not admin:
            admin = User(
                username=DEFAULT_ADMIN["username"],
                is_admin=True
            )
            admin.set_password(DEFAULT_ADMIN["password"])
            db.session.add(admin)
            db.session.commit()

    return app
