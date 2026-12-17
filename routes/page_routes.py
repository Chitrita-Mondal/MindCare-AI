from flask import Blueprint, render_template, redirect, url_for
from flask_login import current_user

pages_bp = Blueprint("pages", __name__)


@pages_bp.route("/login")
def login_page():
    return render_template("login.html")


@pages_bp.route("/register")
def register_page():
    return render_template("register.html")


@pages_bp.route("/dashboard")
def dashboard_page():
    if not current_user.is_authenticated:
        return redirect(url_for("pages.login_page"))

    return render_template("dashboard.html")


@pages_bp.route("/analysis")
def analysis_page():
    if not current_user.is_authenticated:
        return redirect(url_for("pages.login_page"))

    return render_template("analysis.html")


@pages_bp.route("/profile")
def profile_page():
    if not current_user.is_authenticated:
        return redirect(url_for("pages.login_page"))

    return render_template("profile.html")