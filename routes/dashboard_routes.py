from datetime import datetime
from flask import Blueprint, jsonify
from extensions import db
from models import Student

dashboard_bp = Blueprint("dashboard_bp", __name__, url_prefix="/api")


def mark_user_online(user):
    user.last_login_at = datetime.utcnow()
    user.is_online = True
    db.session.commit()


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