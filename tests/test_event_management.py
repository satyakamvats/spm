from datetime import datetime, timedelta

from .conftest import create_user, login
from app.db import get_db


def event_payload(**overrides):
    start = datetime.now() + timedelta(days=3)
    payload = {
        "title": "Campus Design Workshop",
        "description": "A practical workshop for campus makers.",
        "venue": "Seminar Hall 2",
        "event_date": start.isoformat(timespec="minutes"),
        "registration_deadline": (start - timedelta(days=1)).isoformat(timespec="minutes"),
        "seat_limit": "24",
    }
    return {**payload, **overrides}


def test_organizer_creates_event(client, app):
    create_user(app, "Organizer", "organizer@example.com", "organizer")
    login(client, "organizer@example.com")

    response = client.post("/events/new", data=event_payload(), follow_redirects=True)

    assert response.status_code == 200
    assert b"Event published." in response.data
    assert b"Campus Design Workshop" in response.data
    with app.app_context():
        event = get_db().execute("SELECT title, seat_limit FROM events").fetchone()
        assert (event["title"], event["seat_limit"]) == ("Campus Design Workshop", 24)


def test_invalid_event_shows_field_error_and_preserves_values(client, app):
    create_user(app, "Organizer", "organizer@example.com", "organizer")
    login(client, "organizer@example.com")
    payload = event_payload(seat_limit="many", registration_deadline=event_payload()["event_date"])

    response = client.post("/events/new", data=payload)

    assert response.status_code == 400
    assert b"Enter a whole number of seats." in response.data
    assert b"Campus Design Workshop" in response.data
    assert b'value="many"' in response.data


def test_deadline_after_event_is_rejected(client, app):
    create_user(app, "Organizer", "organizer@example.com", "organizer")
    login(client, "organizer@example.com")
    start = datetime.now() + timedelta(days=2)

    response = client.post(
        "/events/new",
        data=event_payload(
            event_date=start.isoformat(timespec="minutes"),
            registration_deadline=(start + timedelta(hours=1)).isoformat(timespec="minutes"),
        ),
    )

    assert response.status_code == 400
    assert b"Registration must close at or before the event starts." in response.data


def test_event_fields_are_limited_and_datetime_format_is_checked(client, app):
    create_user(app, "Organizer", "organizer@example.com", "organizer")
    login(client, "organizer@example.com")

    response = client.post(
        "/events/new",
        data=event_payload(title="T" * 121, event_date="2030-01-01"),
    )

    assert response.status_code == 400
    assert b"Event titles must be 120 characters or fewer." in response.data
    assert b"Enter a valid event date." in response.data


def test_event_edit_validation_preserves_submitted_changes(client, app):
    create_user(app, "Organizer", "organizer@example.com", "organizer")
    login(client, "organizer@example.com")
    client.post("/events/new", data=event_payload())
    with app.app_context():
        event_id = get_db().execute("SELECT id FROM events").fetchone()[0]

    response = client.post(
        f"/events/{event_id}/edit",
        data=event_payload(title="Updated Workshop", seat_limit="0"),
    )

    assert response.status_code == 400
    assert b"Updated Workshop" in response.data
    assert b"Seat limit must be at least 1." in response.data
    with app.app_context():
        saved_title = get_db().execute("SELECT title FROM events WHERE id=?", (event_id,)).fetchone()[0]
        assert saved_title == "Campus Design Workshop"


def test_organizer_can_edit_event(client, app):
    create_user(app, "Organizer", "organizer@example.com", "organizer")
    login(client, "organizer@example.com")
    client.post("/events/new", data=event_payload())
    with app.app_context():
        event_id = get_db().execute("SELECT id FROM events").fetchone()[0]

    response = client.post(
        f"/events/{event_id}/edit",
        data=event_payload(title="Updated Workshop", seat_limit="30"),
        follow_redirects=True,
    )

    assert b"Event updated." in response.data
    with app.app_context():
        event = get_db().execute("SELECT title, seat_limit FROM events WHERE id=?", (event_id,)).fetchone()
        assert (event["title"], event["seat_limit"]) == ("Updated Workshop", 30)


