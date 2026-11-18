# Department Event Registration System ABL 1 Plan

## Scope and assumptions

This plan implements ABL 1 for the Department Event Registration System. ABL 2 is not implemented, but the repository is organised so that its Jira epics, stories and tasks can be linked later. The application is intentionally a small, explainable micro-project for a four-student team.

Assumptions:

- Flask, Python 3.12+, SQLite, server-rendered HTML, and a small amount of browser JavaScript are acceptable.
- Email is represented by an in-app notification so the project has no external mail dependency; the notification service boundary can be replaced by SMTP later.
- The first registered account is not automatically an administrator. Admin access is created with the documented seed command or environment variable.
- Local Kubernetes uses Minikube or kind. A free Render deployment is documented as a fallback.
- The team will replace the sample names and USNs in `docs/contributions.md` before submitting the report.

## Architecture and technology choices

The system uses a modular Flask application with a SQLite database. Routes expose HTML pages and JSON API endpoints. A service layer owns registration rules, while SQLAlchemy models own persistence. Flask-Login handles sessions and Werkzeug handles password hashing. Pytest covers unit and API behaviour.

The deployment path is:

`Jira ERS story -> GitHub issue/branch/commit/PR -> Jenkins -> Docker image -> Kubernetes Service`

The stack is chosen because it keeps the codebase small, supports fast automated tests, has an official Python image, and is straightforward to explain during a viva.

## Repository structure

```text
.
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── extensions.py
│   ├── models.py
│   ├── auth/routes.py
│   ├── events/routes.py
│   ├── registrations/routes.py
│   ├── notifications/routes.py
│   ├── admin/routes.py
│   ├── services/registration_service.py
│   ├── templates/
│   └── static/
├── tests/
├── docs/
├── k8s/
├── Dockerfile
├── docker-compose.yml
├── Jenkinsfile
├── requirements.txt
└── README.md
```

## ABL 1 work split

| Member | Module | Primary deliverables | Suggested stories |
|---|---|---|---|
| Member 1 | Auth and roles | Signup, login, logout, role checks, password hashing | ERS-1, ERS-2 |
| Member 2 | Event management | Create, edit, cancel, browse, deadline validation | ERS-3, ERS-4 |
| Member 3 | Registration and notifications | Seat limit, duplicate prevention, register/unregister, confirmation | ERS-5, ERS-6 |
| Member 4 | Admin and DevOps | Attendee list, CSV export, tests, Docker, Jenkins, Kubernetes, report evidence | ERS-7, ERS-8 |

All members review at least one pull request and participate in integration. The names and USNs remain editable in `docs/contributions.md`.

## Milestone order

1. Freeze scope and stories; create the GitHub repository and `develop` branch.
2. Build the Flask application skeleton, models, authentication and role checks.
3. Add event management and registration rules.
4. Add notifications, attendee list, CSV export and the browser UI.
5. Add unit/API tests and execute the full suite locally.
6. Add GitHub workflow documentation, issue/PR templates, SRS/SDS/UML and AI log.
7. Add Dockerfile, compose file, Jenkinsfile and Kubernetes manifests.
8. Run tests, build the image, validate manifests, and document manual GitHub/Jenkins/cloud actions.

## Time budget

| Work area | Hours | Planned activities |
|---|---:|---|
| Development | 8 | Architecture 0.5, auth/roles 1.5, event management 1.5, registration 1.5, admin/export 1, UI 1, tests 1 |
| CI/CD and deployment | 2 | Docker 0.5, Jenkins 0.5, Kubernetes 0.75, verification 0.25 |
| Team collaboration | 3 | GitHub setup 0.5, branch/PR/review evidence 1.5, report/viva/demo preparation 1 |
| **Total** | **13** | ABL 1 |

## Definition of done

- Core roles and event registration edge cases work through the UI and API.
- Tests cover normal flows and failures such as duplicate registration, full event, expired deadline, cancelled event, and unauthorised actions.
- `PLAN.md`, SRS/SDS/UML, user stories, AI usage, contributions, report scaffold, Git/GitHub guidance, Docker, Jenkins and Kubernetes files are present.
- The test suite passes locally and the Docker build is attempted and reported honestly.
- Any account creation, webhook setup, teammate commits, screenshots, Docker Hub push, or cloud deployment that cannot be performed from this workspace is listed under `MANUAL STEPS FOR ME`.
