import os
from flask import Flask
from extensions import db
from routes.dashboard_routes import dashboard_bp

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL", "sqlite:///shetkari.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
app.register_blueprint(dashboard_bp)

with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return {"status": "Smart Shetkari Sahayak Backend Running"}, 200
