from flask import Flask
from extensions import db
from routes.shelf import shelf_bp
from routes.book import book_bp
from routes.navigation import navigation_bp
from routes.auth import auth_bp
from routes.home import home_bp
from routes.search_routes import search_bp
from routes.admin import admin_bp
from routes.borrow import borrow_bp
from models.book import Book
from datetime import timedelta
from models.notice import Notice, ensure_seed_notices  # noqa: F401 (register table)
from services.vector_service import init_knowledge_base, sync_books_to_vector_db


def create_app():
    app = Flask(__name__)

    app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:123456@localhost:3306/library_nav'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.secret_key = 'your_secret_key_123'
    app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=7)

    db.init_app(app)

    with app.app_context():
        # Ensure schema exists before any seed/sync work.
        db.create_all()
        ensure_seed_notices()

        # Initialize static knowledge and sync book vectors.
        init_knowledge_base()
        sync_books_to_vector_db(Book)

    app.register_blueprint(navigation_bp)
    app.register_blueprint(shelf_bp)
    app.register_blueprint(book_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(home_bp)
    app.register_blueprint(search_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(borrow_bp)

    return app


app = create_app()
