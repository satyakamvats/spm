from datetime import datetime, timedelta

from .conftest import create_user, login
from app.db import get_db


def event_payload(title="Campus Design Workshop"):
    start = datetime.now() + timedelta(days=3)
    return {
        "title": title,
        "description": "A practical workshop for campus makers.",
        "venue": "Seminar Hall 2",
        "event_date": start.isoformat(timespec="minutes"),
        "registration_deadline": (start - timedelta(days=1)).isoformat(timespec="minutes"),
        "seat_limit": "24",
    }


def test_browse_search_includes_organizer_and_status_filter(client, app):
    create_user(app, "Taylor Organizer", "organizer@example.com", "organizer")
    login(client, "organizer@example.com")
    client.post("/events/new", data=event_payload())
    with app.app_context():
        event_id = get_db().execute("SELECT id FROM events").fetchone()[0]
    client.post(f"/events/{event_id}/cancel")

    page = client.get("/")
    assert b'data-organizer="taylor organizer"' in page.data
    assert b"data-status-filter" in page.data
    assert b"data-confirm=\"Cancel this event?" not in page.data
    assert b"Event cancelled. Attendees can no longer register." in page.data


def test_cancel_event_is_idempotent_and_missing_event_is_404(client, app):
    create_user(app, "Organizer", "organizer@example.com", "organizer")
    login(client, "organizer@example.com")
    client.post("/events/new", data=event_payload())
    with app.app_context():
        event_id = get_db().execute("SELECT id FROM events").fetchone()[0]

    client.post(f"/events/{event_id}/cancel")
    already_cancelled = client.post(f"/events/{event_id}/cancel", follow_redirects=True)
    missing = client.post("/events/999/cancel")

    assert b"already cancelled" in already_cancelled.data
    assert missing.status_code == 404


def test_browse_event_content_is_escaped(client, app):
    create_user(app, "Organizer", "organizer@example.com", "organizer")
    login(client, "organizer@example.com")

    response = client.post(
        "/events/new",
        data=event_payload(title="<script>alert(1)</script>"),
        follow_redirects=True,
    )

    assert b"&lt;script&gt;alert(1)&lt;/script&gt;" in response.data
    assert b"<script>alert(1)</script>" not in response.data
