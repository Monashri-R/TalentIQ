
from flask import Flask
from config import Config
import os


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
    os.makedirs(app.config["STORED_RESUME_FOLDER"], exist_ok=True)
    
    # Initialize SQLite database
    from app.database import init_db

    with app.app_context():
        init_db()

    # Register routes
    from app.routes import main

    app.register_blueprint(main)

    return app
