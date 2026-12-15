from datetime import datetime, timedelta
from .conftest import create_user, login
from app.db import get_db

def make_event(app, organizer_id, seats=1, past_deadline=False):
    with app.app_context():
        now=datetime.now(); deadline=now-timedelta(hours=1) if past_deadline else now+timedelta(days=1)
        result=get_db().execute("INSERT INTO events(title,description,venue,event_date,registration_deadline,seat_limit,organizer_id) VALUES(?,?,?,?,?,?,?)", ("Tech Talk","Learn","Seminar Hall",(now+timedelta(days=2)).isoformat(timespec="minutes"),deadline.isoformat(timespec="minutes"),seats,organizer_id)); get_db().commit(); return result.lastrowid

def test_health_and_signup(client):
    assert client.get("/health").json["status"] == "ok"
    assert b"Account created" in client.post("/signup", data={"name":"A","email":"a@example.com","password":"secret1"}, follow_redirects=True).data

def test_registration_duplicate_and_notification(app, client):
    create_user(app,"Org","org@example.com","organizer"); create_user(app,"Stu","stu@example.com")
    with app.app_context(): org=get_db().execute("SELECT id FROM users WHERE email='org@example.com'").fetchone()[0]
    event_id=make_event(app, org); login(client,"stu@example.com")
    assert b"Registration confirmed" in client.post(f"/events/{event_id}/register", follow_redirects=True).data
    assert b"already registered" in client.post(f"/events/{event_id}/register", follow_redirects=True).data
    assert b"Registration confirmed" in client.get("/notifications").data

def test_full_event_and_deadline(app, client):
    create_user(app,"Org","org@example.com","organizer"); create_user(app,"A","a@example.com"); create_user(app,"B","b@example.com")
    with app.app_context(): org=get_db().execute("SELECT id FROM users WHERE email='org@example.com'").fetchone()[0]
    event_id=make_event(app,org,seats=1); login(client,"a@example.com"); client.post(f"/events/{event_id}/register")
    login(client,"b@example.com"); assert b"No seats" in client.post(f"/events/{event_id}/register", follow_redirects=True).data
    late_id=make_event(app,org,past_deadline=True); assert b"deadline has passed" in client.post(f"/events/{late_id}/register", follow_redirects=True).data

def test_organizer_can_export_csv_but_student_cannot(app, client):
    create_user(app,"Org","org@example.com","organizer"); create_user(app,"Stu","stu@example.com")
    with app.app_context(): org=get_db().execute("SELECT id FROM users WHERE email='org@example.com'").fetchone()[0]
    event_id=make_event(app,org); login(client,"stu@example.com"); assert client.get(f"/events/{event_id}/attendees.csv").status_code == 302
    login(client,"org@example.com"); assert client.get(f"/events/{event_id}/attendees.csv").mimetype == "text/csv"

def event_form(title="Workshop", seats=2):
    now = datetime.now()
    return {
        "title": title,
        "description": "A useful department workshop",
        "venue": "Seminar Hall",
        "event_date": (now + timedelta(days=2)).isoformat(timespec="minutes"),
        "registration_deadline": (now + timedelta(days=1)).isoformat(timespec="minutes"),
        "seat_limit": str(seats),
    }

def test_signup_rejects_short_password_and_duplicate_email(client):
    weak = client.post("/signup", data={"name": "A", "email": "a@example.com", "password": "123"}, follow_redirects=True)
    assert b"at least 6 characters" in weak.data
    first = client.post("/signup", data={"name": "A", "email": "a@example.com", "password": "secret1"}, follow_redirects=True)
    assert b"Account created" in first.data
    duplicate = client.post("/signup", data={"name": "Another", "email": "a@example.com", "password": "secret1"}, follow_redirects=True)
    assert b"already registered" in duplicate.data

def test_student_cannot_create_event_or_view_api_requires_no_login(app, client):
    create_user(app, "Stu", "stu@example.com")
    login(client, "stu@example.com")
    response = client.post("/events/new", data=event_form(), follow_redirects=True)
    assert b"permission" in response.data
    assert client.get("/api/events").status_code == 200

def test_organizer_can_create_edit_and_cancel_event(app, client):
    create_user(app, "Org", "org@example.com", "organizer")
    login(client, "org@example.com")
    created = client.post("/events/new", data=event_form("Original"), follow_redirects=True)
    assert b"Event published" in created.data
    with app.app_context():
        event_id = get_db().execute("SELECT id FROM events WHERE title='Original'").fetchone()[0]
    edited = client.post(f"/events/{event_id}/edit", data=event_form("Updated"), follow_redirects=True)
    assert b"Event updated" in edited.data
    cancelled = client.post(f"/events/{event_id}/cancel", follow_redirects=True)
    assert b"Event cancelled" in cancelled.data

def test_student_can_unregister_and_registration_is_removed(app, client):
    create_user(app, "Org", "org@example.com", "organizer"); create_user(app, "Stu", "stu@example.com")
    with app.app_context(): org = get_db().execute("SELECT id FROM users WHERE email='org@example.com'").fetchone()[0]
    event_id = make_event(app, org)
    login(client, "stu@example.com")
    client.post(f"/events/{event_id}/register")
    response = client.post(f"/events/{event_id}/unregister", follow_redirects=True)
    assert b"Registration removed" in response.data
    with app.app_context():
        assert get_db().execute("SELECT COUNT(*) FROM registrations WHERE event_id=?", (event_id,)).fetchone()[0] == 0

def test_event_validation_rejects_deadline_after_event_date(app, client):
    create_user(app, "Org", "org@example.com", "organizer")
    login(client, "org@example.com")
    data = event_form()
    data["registration_deadline"] = (datetime.now() + timedelta(days=3)).isoformat(timespec="minutes")
    response = client.post("/events/new", data=data, follow_redirects=True)
    assert b"cannot be after the event date" in response.data

def test_api_events_returns_created_event(app, client):
    create_user(app, "Org", "org@example.com", "organizer")
    with app.app_context():
        org = get_db().execute("SELECT id FROM users WHERE email='org@example.com'").fetchone()[0]
    event_id = make_event(app, org)
    response = client.get("/api/events")
    assert response.is_json
    assert any(item["id"] == event_id and item["title"] == "Tech Talk" for item in response.json)
