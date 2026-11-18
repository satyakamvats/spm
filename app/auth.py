from functools import wraps
from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash
from .db import get_db

bp = Blueprint("auth", __name__)


def current_user():
    user_id = session.get("user_id")
    return get_db().execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone() if user_id else None


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if current_user() is None:
            flash("Please log in first.", "error"); return redirect(url_for("auth.login"))
        return view(*args, **kwargs)
    return wrapped


def role_required(*roles):
    def decorator(view):
        @wraps(view)
        @login_required
        def wrapped(*args, **kwargs):
            if current_user()["role"] not in roles:
                flash("You do not have permission for that action.", "error"); return redirect(url_for("events.list_events"))
            return view(*args, **kwargs)
        return wrapped
    return decorator


@bp.route("/signup", methods=("GET", "POST"))
def signup():
    if request.method == "POST":
        name = request.form.get("name", "").strip(); email = request.form.get("email", "").strip().lower(); password = request.form.get("password", "")
        if not name or not email or len(password) < 6:
            flash("Name, email and a password of at least 6 characters are required.", "error")
        else:
            db = get_db()
            try:
                db.execute("INSERT INTO users(name,email,password_hash,role) VALUES(?,?,?,?)", (name, email, generate_password_hash(password), "student")); db.commit(); flash("Account created. Please log in.", "success"); return redirect(url_for("auth.login"))
            except Exception:
                flash("That email is already registered.", "error")
    return render_template("auth/signup.html")


@bp.route("/login", methods=("GET", "POST"))
def login():
    if request.method == "POST":
        user = get_db().execute("SELECT * FROM users WHERE email = ?", (request.form.get("email", "").strip().lower(),)).fetchone()
        if user and check_password_hash(user["password_hash"], request.form.get("password", "")):
            session.clear(); session["user_id"] = user["id"]; return redirect(url_for("events.list_events"))
        flash("Invalid email or password.", "error")
    return render_template("auth/login.html")


@bp.post("/logout")
def logout():
    session.clear(); return redirect(url_for("events.list_events"))
