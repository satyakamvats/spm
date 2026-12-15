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


def test_unregister_is_confirmed_and_idempotent(app, client):
    create_user(app, "Org", "org@example.com", "organizer")
    create_user(app, "Stu", "stu@example.com")
    with app.app_context():
        org = get_db().execute("SELECT id FROM users WHERE email='org@example.com'").fetchone()[0]
    event_id = make_event(app, org)
    login(client, "stu@example.com")
    client.post(f"/events/{event_id}/register")

    removed = client.post(f"/events/{event_id}/unregister", follow_redirects=True)
    assert b"registration was cancelled" in removed.data
    assert b"cancelled" in client.get("/notifications").data
    duplicate = client.post(f"/events/{event_id}/unregister", follow_redirects=True)
    assert b"not registered" in duplicate.data


def test_notification_empty_state_and_event_missing(app, client):
    create_user(app, "Stu", "stu@example.com")
    login(client, "stu@example.com")
    assert b"all caught up" in client.get("/notifications").data
    assert client.post("/events/999/unregister").status_code == 404
