from datetime import datetime
from extensions import db


class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    phone = db.Column(db.String(20), nullable=True, index=True)
    is_online = db.Column(db.Boolean, default=True, nullable=False)
    last_login_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False, index=True)