from flask import Flask
from .config import Config
from .database import db
from .routes import api

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    app.register_blueprint(api, url_prefix="/api")

    @app.route("/")
    def index():
        from flask import jsonify
        return jsonify({
            "message": "Welcome to the TaskManager API!",
            "status": "running",
            "docs": "/api/"
        })

    with app.app_context():
        db.create_all()

    return app