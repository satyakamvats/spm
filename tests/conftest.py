import os, tempfile, pytest
from app import create_app
from app.db import init_db, get_db

@pytest.fixture()
def app():
    fd, path = tempfile.mkstemp(); os.close(fd)
    app = create_app({"TESTING": True, "DATABASE": path, "SECRET_KEY": "test"})
    with app.app_context(): init_db()
    yield app
    os.unlink(path)

@pytest.fixture()
def client(app): return app.test_client()

def create_user(app, name, email, role="student"):
    from werkzeug.security import generate_password_hash
    with app.app_context():
        db=get_db(); db.execute("INSERT INTO users(name,email,password_hash,role) VALUES(?,?,?,?)", (name,email,generate_password_hash("secret1"),role)); db.commit()

def login(client, email): return client.post("/login", data={"email":email,"password":"secret1"}, follow_redirects=True)
