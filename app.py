
from flask import Flask
from config import Config
from database import db
from database.models import User
from routes.ai_routes import ai_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    app.register_blueprint(ai_bp, url_prefix="/api/ai")

    db.init_app(app)

    @app.route("/")
    def home():
        return "MindCare AI is running successfully!"

    return app


if __name__ == "__main__":
    app = create_app()

    with app.app_context():
        db.create_all()

    app.run(debug=True)