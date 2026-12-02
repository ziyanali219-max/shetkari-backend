from datetime import datetime
from flask import Blueprint, jsonify, request
from extensions import db
from models import Student

dashboard_bp = Blueprint("dashboard_bp", __name__, url_prefix="/api")


def mark_user_online(user):
    user.last_login_at = datetime.utcnow()
    user.is_online = True
    db.session.commit()


@dashboard_bp.route("/dashboard/login", methods=["POST"])
def dashboard_login():
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()
    phone = (data.get("phone") or "").strip()

    if not name:
        return jsonify({"error": "Name is required"}), 400

    user = None
    if phone:
        user = Student.query.filter_by(phone=phone).first()

    if user is None:
        user = Student(
            name=name,
            phone=phone or None,
            is_online=True,
            last_login_at=datetime.utcnow(),
        )
        db.session.add(user)
    else:
        user.name = name
        user.is_online = True
        user.last_login_at = datetime.utcnow()

    db.session.commit()
    return jsonify({"status": "ok", "id": user.id, "name": user.name}), 200


@dashboard_bp.route("/dashboard/recent-users", methods=["GET"])
def get_recent_users():
    users = (
        Student.query.filter(Student.name.isnot(None), Student.name != "")
        .order_by(Student.last_login_at.desc(), Student.id.desc())
        .limit(50)
        .all()
    )

    result = []
    for idx, u in enumerate(users, start=1):
        result.append({
            "rank": idx,
            "id": u.id,
            "name": u.name.strip(),
            "is_online": bool(getattr(u, "is_online", True)),
            "last_login_at": u.last_login_at.isoformat() if getattr(u, "last_login_at", None) else None,
        })

    return jsonify({"users": result}), 200