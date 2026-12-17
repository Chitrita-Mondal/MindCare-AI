from flask import Blueprint, request, jsonify, session
from flask_login import login_required, current_user, logout_user

from database import db
from database.models import User

account_bp = Blueprint("account", __name__)

MIN_PASSWORD_LENGTH = 8


@account_bp.route("/profile", methods=["GET"])
@login_required
def get_profile():
    created = current_user.created_at

    return jsonify({
        "username": current_user.username,
        "email": current_user.email,
        "member_since": created.strftime("%d %B %Y") if created else "Not available"
    })


@account_bp.route("/change-password", methods=["POST"])
@login_required
def change_password():
    data = request.get_json(silent=True) or {}

    current_password = data.get("current_password", "")
    new_password = data.get("new_password", "")
    confirm_password = data.get("confirm_password", "")

    if not all(isinstance(p, str) for p in
               (current_password, new_password, confirm_password)):
        return jsonify({"error": "Invalid input."}), 400

    if not current_user.check_password(current_password):
        return jsonify({"error": "Current password is incorrect."}), 403

    if len(new_password) < MIN_PASSWORD_LENGTH:
        return jsonify({
            "error": f"New password must be at least {MIN_PASSWORD_LENGTH} characters."
        }), 400

    if new_password != confirm_password:
        return jsonify({"error": "New passwords do not match."}), 400

    if new_password == current_password:
        return jsonify({
            "error": "New password must be different from the current one."
        }), 400

    try:
        current_user.set_password(new_password)
        db.session.commit()
        return jsonify({"message": "Password changed successfully."})

    except Exception:
        db.session.rollback()
        return jsonify({"error": "Could not change the password."}), 500


@account_bp.route("/delete", methods=["POST"])
@login_required
def delete_account():
    data = request.get_json(silent=True) or {}

    if data.get("confirm") != "DELETE":
        return jsonify({"error": "Please type DELETE to confirm."}), 400

    password = data.get("password", "")

    if not isinstance(password, str) or not current_user.check_password(password):
        return jsonify({"error": "Incorrect password."}), 403

    user_id = current_user.id

    try:
        logout_user()
        user = db.session.get(User, user_id)

        if user:
            db.session.delete(user)
            db.session.commit()

        session.clear()
        return jsonify({"message": "Your account has been deleted."})

    except Exception:
        db.session.rollback()
        return jsonify({"error": "Could not delete the account."}), 500