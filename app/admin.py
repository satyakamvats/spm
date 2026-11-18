import csv
import io
from flask import Blueprint, Response, render_template
from .auth import role_required, current_user
from .db import get_db

bp = Blueprint("admin", __name__)


def owned_event(event_id):
    event = get_db().execute("SELECT * FROM events WHERE id=?", (event_id,)).fetchone()
    if not event: return None, ("Event not found", 404)
    if current_user()["role"] != "admin" and event["organizer_id"] != current_user()["id"]: return event, ("Forbidden", 403)
    return event, None


@bp.get("/events/<int:event_id>/attendees")
@role_required("organizer", "admin")
def attendees(event_id):
    event, error = owned_event(event_id)
    if error: return error
    rows = get_db().execute("SELECT u.name,u.email,r.registered_at FROM registrations r JOIN users u ON u.id=r.student_id WHERE r.event_id=? ORDER BY r.registered_at", (event_id,)).fetchall()
    return render_template("events/attendees.html", event=event, attendees=rows)


@bp.get("/events/<int:event_id>/attendees.csv")
@role_required("organizer", "admin")
def attendees_csv(event_id):
    event, error = owned_event(event_id)
    if error: return error
    rows = get_db().execute("SELECT u.name,u.email,r.registered_at FROM registrations r JOIN users u ON u.id=r.student_id WHERE r.event_id=?", (event_id,)).fetchall()
    out = io.StringIO(); writer = csv.writer(out); writer.writerow(["Name", "Email", "Registered At"]); writer.writerows([[r["name"], r["email"], r["registered_at"]] for r in rows])
    return Response(out.getvalue(), mimetype="text/csv", headers={"Content-Disposition": f"attachment; filename=event-{event_id}-attendees.csv"})
