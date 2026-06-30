from flask import Flask
from dotenv import load_dotenv
import os
from app.routes import main

def create_app():
    load_dotenv(override=True)
    template_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'templates')
    app = Flask(__name__, template_folder=template_path)
    app.secret_key = os.getenv("SECRET_KEY", "default_secret_key")

    app.register_blueprint(main)

    return app
