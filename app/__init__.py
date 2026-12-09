import os
import click
from flask import Flask
from .db import close_db, get_db, init_db


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(SECRET_KEY=os.environ.get("SECRET_KEY", "dev-only-change-me"), DATABASE=os.path.join(app.instance_path, "events.db"))
    if test_config:
        app.config.update(test_config)
    os.makedirs(app.instance_path, exist_ok=True)
    app.teardown_appcontext(close_db)
    from .auth import bp as auth_bp
    from .events import bp as events_bp
    from .registrations import bp as registrations_bp
    from .admin import bp as admin_bp
    app.register_blueprint(auth_bp); app.register_blueprint(events_bp); app.register_blueprint(registrations_bp); app.register_blueprint(admin_bp)

    @app.cli.command("init-db")
    def init_db_command():
        init_db(); print("Database initialised.")

    @app.cli.command("create-user")
    @click.option("--name", prompt=True)
    @click.option("--email", prompt=True)
    @click.option("--role", type=click.Choice(["student", "organizer", "admin"]), default="organizer")
    @click.option("--password", prompt=True, hide_input=True, confirmation_prompt=True)
    def create_user_command(name, email, role, password):
        from werkzeug.security import generate_password_hash
        db = get_db()
        db.execute("INSERT INTO users(name,email,password_hash,role) VALUES(?,?,?,?)", (name, email.lower().strip(), generate_password_hash(password), role))
        db.commit()
        print(f"Created {role} user: {email}")

    @app.get("/health")
    def health():
        return {"status": "ok", "service": "department-event-registration"}

    @app.context_processor
    def inject_user():
        from .auth import current_user
        return {"current_user": current_user()}
    return app
