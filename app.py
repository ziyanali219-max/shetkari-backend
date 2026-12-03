import os
from flask import Flask
from extensions import db
from routes.dashboard_routes import dashboard_bp


def _resolve_database_uri() -> str:
    raw_url = (os.environ.get("DATABASE_URL") or "").strip()
    if raw_url:
        if raw_url.startswith("postgres://"):
            return raw_url.replace("postgres://", "postgresql://", 1)
        return raw_url
    return "sqlite:///shetkari.db"


app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = _resolve_database_uri()
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
app.register_blueprint(dashboard_bp)

with app.app_context():
    db.create_all()


@app.route("/")
def home():
    return {"status": "Smart Shetkari Sahayak Backend Running"}, 200