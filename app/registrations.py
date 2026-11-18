from datetime import datetime
from flask import Blueprint, flash, redirect, url_for
from .auth import current_user, login_required
from .db import get_db

bp = Blueprint("registrations", __name__)


@bp.post("/events/<int:event_id>/register")
@login_required
def register(event_id):
    user = current_user()
    if user["role"] != "student": flash("Only student accounts can register.", "error"); return redirect(url_for("events.list_events"))
    db = get_db(); event = db.execute("SELECT * FROM events WHERE id=?", (event_id,)).fetchone()
    if not event: return ("Event not found", 404)
    if event["status"] == "cancelled": flash("Cancelled events cannot accept registrations.", "error")
    elif datetime.fromisoformat(event["registration_deadline"]) < datetime.now(): flash("The registration deadline has passed.", "error")
    elif db.execute("SELECT 1 FROM registrations WHERE event_id=? AND student_id=?", (event_id, user["id"])).fetchone(): flash("You are already registered.", "error")
    elif db.execute("SELECT COUNT(*) FROM registrations WHERE event_id=?", (event_id,)).fetchone()[0] >= event["seat_limit"]: flash("No seats are available.", "error")
    else:
        db.execute("INSERT INTO registrations(event_id,student_id) VALUES(?,?)", (event_id, user["id"]))
        db.execute("INSERT INTO notifications(user_id,message) VALUES(?,?)", (user["id"], f"Registration confirmed for {event['title']} at {event['venue']}.")); db.commit(); flash("Registration confirmed.", "success")
    return redirect(url_for("events.list_events"))


@bp.post("/events/<int:event_id>/unregister")
@login_required
def unregister(event_id):
    db = get_db(); db.execute("DELETE FROM registrations WHERE event_id=? AND student_id=?", (event_id, current_user()["id"])); db.commit(); flash("Registration removed.", "success"); return redirect(url_for("events.list_events"))


@bp.get("/notifications")
@login_required
def notifications():
    rows = get_db().execute("SELECT * FROM notifications WHERE user_id=? ORDER BY created_at DESC", (current_user()["id"],)).fetchall()
    return "<h1>Notifications</h1>" + "".join(f"<p>{r['message']} ({r['created_at']})</p>" for r in rows)
