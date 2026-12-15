from datetime import datetime

from flask import Blueprint, flash, jsonify, redirect, render_template, request, url_for

from .auth import current_user, role_required
from .db import get_db

bp = Blueprint("events", __name__)

EVENT_FIELDS = (
    "title",
    "description",
    "venue",
    "event_date",
    "registration_deadline",
    "seat_limit",
)


def parse_event_form(form):
    data = {field: form.get(field, "").strip() for field in EVENT_FIELDS}
    data["seat_limit_input"] = data["seat_limit"]
    try:
        data["seat_limit"] = int(data["seat_limit"])
    except (TypeError, ValueError):
        data["seat_limit"] = None
    return data


def valid_event(data):
    errors = {}
    for field in ("title", "description", "venue", "event_date", "registration_deadline"):
        if not data[field]:
            errors[field] = "This field is required."

    if not data["title"]:
        errors["title"] = "Enter an event title."
    if not data["description"]:
        errors["description"] = "Add a short description for attendees."
    if not data["venue"]:
        errors["venue"] = "Enter where the event will take place."
    if len(data["title"]) > 120:
        errors["title"] = "Event titles must be 120 characters or fewer."
    if len(data["description"]) > 2000:
        errors["description"] = "Descriptions must be 2,000 characters or fewer."
    if len(data["venue"]) > 160:
        errors["venue"] = "Venue names must be 160 characters or fewer."

    if data["seat_limit"] is None:
        errors["seat_limit"] = "Enter a whole number of seats."
    elif data["seat_limit"] < 1:
        errors["seat_limit"] = "Seat limit must be at least 1."

    event_date = deadline = None
    for field, label in (("event_date", "event date"), ("registration_deadline", "registration deadline")):
        if data[field]:
            try:
                parsed = datetime.strptime(data[field], "%Y-%m-%dT%H:%M")
                if field == "event_date":
                    event_date = parsed
                else:
                    deadline = parsed
            except ValueError:
                errors[field] = f"Enter a valid {label}."

    if event_date and deadline and deadline > event_date:
        errors["registration_deadline"] = "Registration must close at or before the event starts."

    return errors


def event_form_values(data):
    values = dict(data)
    if values.get("seat_limit") is None:
        values["seat_limit"] = values.get("seat_limit_input", "")
    values.pop("seat_limit_input", None)
    return values


def render_event_form(event, data, errors=None, status=200):
    return render_template("events/form.html", event=event, form_data=data, errors=errors or {}), status


@bp.get("/")
def list_events():
    events = get_db().execute(
        """SELECT e.*, u.name organizer,
                  (SELECT COUNT(*) FROM registrations r WHERE r.event_id=e.id) attendee_count
           FROM events e JOIN users u ON u.id=e.organizer_id
           ORDER BY event_date"""
    ).fetchall()
    registered_event_ids = set()
    user = current_user()
    if user and user["role"] == "student":
        registered_event_ids = {row[0] for row in get_db().execute(
            "SELECT event_id FROM registrations WHERE student_id=?", (user["id"],)
        ).fetchall()}
    return render_template("events/list.html", events=events, registered_event_ids=registered_event_ids)


@bp.route("/events/new", methods=("GET", "POST"))
@role_required("organizer", "admin")
def create_event():
    if request.method == "POST":
        data = parse_event_form(request.form)
        errors = valid_event(data)
        if errors:
            flash("Please correct the highlighted event details.", "error")
            return render_event_form(None, event_form_values(data), errors, 400)

        db = get_db()
        data.pop("seat_limit_input", None)
        data["organizer_id"] = current_user()["id"]
        db.execute(
            """INSERT INTO events(title,description,venue,event_date,registration_deadline,seat_limit,organizer_id)
               VALUES(:title,:description,:venue,:event_date,:registration_deadline,:seat_limit,:organizer_id)""",
            data,
        )
        db.commit()
        flash("Event published.", "success")
        return redirect(url_for("events.list_events"))

    return render_event_form(None, {"title": "", "description": "", "venue": "", "event_date": "", "registration_deadline": "", "seat_limit": 50})


@bp.route("/events/<int:event_id>/edit", methods=("GET", "POST"))
@role_required("organizer", "admin")
def edit_event(event_id):
    db = get_db()
    event = db.execute("SELECT * FROM events WHERE id=?", (event_id,)).fetchone()
    if not event:
        return ("Event not found", 404)
    if current_user()["role"] != "admin" and event["organizer_id"] != current_user()["id"]:
        return ("Forbidden", 403)

    if request.method == "POST":
        data = parse_event_form(request.form)
        errors = valid_event(data)
        if errors:
            flash("Please correct the highlighted event details.", "error")
            return render_event_form(event, event_form_values(data), errors, 400)

        data.pop("seat_limit_input", None)
        db.execute(
            """UPDATE events SET title=:title,description=:description,venue=:venue,
               event_date=:event_date,registration_deadline=:registration_deadline,seat_limit=:seat_limit
               WHERE id=:id""",
            {**data, "id": event_id},
        )
        db.commit()
        flash("Event updated.", "success")
        return redirect(url_for("events.list_events"))

    return render_event_form(event, dict(event))


@bp.post("/events/<int:event_id>/cancel")
@role_required("organizer", "admin")
def cancel_event(event_id):
    db = get_db()
    event = db.execute("SELECT * FROM events WHERE id=?", (event_id,)).fetchone()
    if not event:
        return ("Event not found", 404)
    if current_user()["role"] != "admin" and event["organizer_id"] != current_user()["id"]:
        return ("Forbidden", 403)
    if event["status"] == "cancelled":
        flash("This event was already cancelled.", "error")
    else:
        db.execute("UPDATE events SET status='cancelled' WHERE id=?", (event_id,))
        db.commit()
        flash("Event cancelled. Attendees can no longer register.", "success")
    return redirect(url_for("events.list_events"))


@bp.get("/api/events")
def api_events():
    rows = get_db().execute(
        "SELECT id,title,description,venue,event_date,registration_deadline,seat_limit,status FROM events ORDER BY event_date"
    ).fetchall()
    return jsonify([dict(row) for row in rows])
