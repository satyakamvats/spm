from datetime import datetime
from flask import Blueprint, flash, jsonify, redirect, render_template, request, url_for
from .auth import current_user, role_required
from .db import get_db

bp = Blueprint("events", __name__)


def parse_event_form(form):
    try: seats = int(form.get("seat_limit", "0"))
    except ValueError: seats = 0
    return {"title": form.get("title", "").strip(), "description": form.get("description", "").strip(), "venue": form.get("venue", "").strip(), "event_date": form.get("event_date", "").strip(), "registration_deadline": form.get("registration_deadline", "").strip(), "seat_limit": seats}


def valid_event(data):
    if not all(data[k] for k in ("title", "description", "venue", "event_date", "registration_deadline")) or data["seat_limit"] < 1:
        return "All fields are required and seat limit must be positive."
    try:
        event_date = datetime.fromisoformat(data["event_date"]); deadline = datetime.fromisoformat(data["registration_deadline"])
        if deadline > event_date: return "Registration deadline cannot be after the event date."
    except ValueError: return "Dates must use the browser date/time format."
    return None


@bp.get("/")
def list_events():
    events = get_db().execute("SELECT e.*, u.name organizer, (SELECT COUNT(*) FROM registrations r WHERE r.event_id=e.id) attendee_count FROM events e JOIN users u ON u.id=e.organizer_id ORDER BY event_date").fetchall()
    registered_event_ids = set()
    user = current_user()
    if user and user["role"] == "student":
        registered_event_ids = {row[0] for row in get_db().execute("SELECT event_id FROM registrations WHERE student_id=?", (user["id"],)).fetchall()}
    return render_template("events/list.html", events=events, registered_event_ids=registered_event_ids)


@bp.route("/events/new", methods=("GET", "POST"))
@role_required("organizer", "admin")
def create_event():
    if request.method == "POST":
        data = parse_event_form(request.form); error = valid_event(data)
        if error: flash(error, "error")
        else:
            db = get_db(); data["organizer_id"] = current_user()["id"]
            db.execute("INSERT INTO events(title,description,venue,event_date,registration_deadline,seat_limit,organizer_id) VALUES(:title,:description,:venue,:event_date,:registration_deadline,:seat_limit,:organizer_id)", data); db.commit(); flash("Event published.", "success"); return redirect(url_for("events.list_events"))
    return render_template("events/form.html", event=None)


@bp.route("/events/<int:event_id>/edit", methods=("GET", "POST"))
@role_required("organizer", "admin")
def edit_event(event_id):
    db = get_db(); event = db.execute("SELECT * FROM events WHERE id=?", (event_id,)).fetchone()
    if not event: return ("Event not found", 404)
    if current_user()["role"] != "admin" and event["organizer_id"] != current_user()["id"]: return ("Forbidden", 403)
    if request.method == "POST":
        data = parse_event_form(request.form); error = valid_event(data)
        if error: flash(error, "error")
        else:
            db.execute("UPDATE events SET title=:title,description=:description,venue=:venue,event_date=:event_date,registration_deadline=:registration_deadline,seat_limit=:seat_limit WHERE id=:id", {**data, "id": event_id}); db.commit(); flash("Event updated.", "success"); return redirect(url_for("events.list_events"))
    return render_template("events/form.html", event=event)


@bp.post("/events/<int:event_id>/cancel")
@role_required("organizer", "admin")
def cancel_event(event_id):
    db = get_db(); event = db.execute("SELECT * FROM events WHERE id=?", (event_id,)).fetchone()
    if not event: return ("Event not found", 404)
    if current_user()["role"] != "admin" and event["organizer_id"] != current_user()["id"]: return ("Forbidden", 403)
    db.execute("UPDATE events SET status='cancelled' WHERE id=?", (event_id,)); db.commit(); flash("Event cancelled.", "success"); return redirect(url_for("events.list_events"))


@bp.get("/api/events")
def api_events():
    rows = get_db().execute("SELECT id,title,description,venue,event_date,registration_deadline,seat_limit,status FROM events ORDER BY event_date").fetchall()
    return jsonify([dict(row) for row in rows])
