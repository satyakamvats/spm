# Department Event Registration System

ABL 1 micro-project for Siddaganga Institute of Technology. Flask + SQLite with student, organizer/faculty and admin roles.

## Install on Windows

Install Python 3.12+, Git for Windows, Docker Desktop, kubectl and Minikube. With Chocolatey run `choco install python git docker-desktop kubernetes-cli minikube -y`. Verify with `python --version`, `git --version`, `docker --version`, `kubectl version --client`, and `minikube version`. Docker Hub and Render accounts are optional.

## Run and test

Run: `python -m venv .venv`, then `.\\.venv\\Scripts\\Activate.ps1`, then `python -m pip install -r requirements.txt`, set `$env:FLASK_APP = "wsgi.py"`, run `flask init-db`, `flask run --debug`, and in another terminal run `pytest --cov=app`. Open `http://127.0.0.1:5000`.

## Docker

Run `docker build -t YOUR_DOCKERHUB_USER/department-event-registration:v1.0.1 .` and `docker compose up --build`. The image scheme is `v1.0.<Jenkins BUILD_NUMBER>` and Compose serves port 8000.

## Kubernetes

Run `minikube start`, build the image, run `minikube image load IMAGE:TAG`, then apply the Secret, PVC and manifests, run `kubectl rollout status deployment/event-registration`, and use `minikube service event-registration`. The PVC keeps SQLite data across normal pod replacement. Replace the image name first. Render fallback: build `pip install -r requirements.txt`; start `gunicorn --bind 0.0.0.0:$PORT wsgi:app`; set `SECRET_KEY`.

## Jenkins

Run Jenkins in Docker with `docker compose -f docker-compose.jenkins.yml build` and `docker compose -f docker-compose.jenkins.yml up -d`. Open `http://localhost:8081` and follow `docs/jenkins-setup.md` for plugins, credentials, GitHub webhook and pipeline configuration. The pipeline uses `v1.0.<BUILD_NUMBER>` image tags.

## Viva Q&A

1. Flask is small, modular, testable and container-friendly. 2. SQLite is zero-setup relational persistence. 3. Passwords use Werkzeug salted hashes. 4. Roles use sessions and decorators. 5. Duplicates are blocked in code and by a unique constraint. 6. Full events are checked before insertion. 7. Deadlines are compared with current time. 8. Notifications are in-app to avoid mail setup. 9. CSV is a server-side organizer export. 10. `/health` supports Kubernetes readiness. 11. Jenkins automates checkout, tests, image and deployment. 12. Version tags make releases traceable. 13. Multi-stage Docker separates builder and runtime. 14. Kubernetes maintains rollout state. 15. ERS IDs link Jira to GitHub activity.

## MANUAL STEPS FOR ME

- Install the tools and configure Docker Desktop/Minikube.
- Create the GitHub repo, add teammates, create `main` and `develop`, and protect `main`.
- Create Jira issues from `docs/user-stories.md`; use ERS branch and commit commands in `CONTRIBUTING.md`.
- Replace sample names/USNs and add actual evidence in `docs/contributions.md`.
- Create the Jenkins job, credentials and webhook from `docs/jenkins-setup.md`.
- Push the versioned Docker image and deploy the Kubernetes manifests.
- Capture the screenshots listed in `REPORT.md`. This workspace cannot create accounts, teammate commits, external webhooks or real screenshots.
- Complete the Jira WBS, story map, Planning Poker and SDLC evidence using `docs/abl2-plan.md`, `docs/jira-backlog.csv` and `docs/evidence-checklist.md`.
