# ABL 1 Report Scaffold

Use Times New Roman 12 pt, single spacing, and at least 20 pages excluding the cover.

## Cover page

Siddaganga Institute of Technology; Department of Computer Science and Engineering; Software Engineering and Project Management (S5CCS02); Activity Based Learning; Department Event Registration System; four names/USNs; 2026-27.

## Introduction

The Department Event Registration System is a micro-project developed for ABL 1 to demonstrate an end-to-end software delivery lifecycle. Academic events are often announced through disconnected messages and attendance is tracked manually. The proposed system provides one place for students to browse events and register, while organizers and administrators manage events and attendance.

The work follows the ABL objective by combining AI-assisted development with Git/GitHub, automated testing, Jenkins CI/CD, Docker and Kubernetes. ERS story identifiers are preserved so the same baseline can be managed in Jira during ABL 2.

## Technical Details

The implementation uses Flask with SQLite and server-rendered HTML. Blueprints divide authentication, event management, registration and administration. Passwords use salted hashes. SQLite stores users, events, registrations and notifications, with a unique `(event_id, student_id)` constraint. Registration validates role, event status, deadline, capacity and duplicate state before creating a registration and confirmation notification.

Pytest tests signup, health checks, successful registration, duplicate registration, full capacity, expired deadline, role protection and CSV export. A multi-stage Dockerfile produces a small runtime image. Jenkins checks out code, installs dependencies, publishes tests, builds and pushes a versioned image, and applies Kubernetes manifests. Kubernetes exposes a Service and probes `/health`.

## Results

1. GitHub repository and branches — `[SCREENSHOT PLACEHOLDER]`
2. Signup and login — `[SCREENSHOT PLACEHOLDER]`
3. Browse events — `[SCREENSHOT PLACEHOLDER]`
4. Organizer event form — `[SCREENSHOT PLACEHOLDER]`
5. Successful registration and notification — `[SCREENSHOT PLACEHOLDER]`
6. Duplicate/full/deadline messages — `[SCREENSHOT PLACEHOLDER]`
7. Attendee list and CSV — `[SCREENSHOT PLACEHOLDER]`
8. Pytest and coverage — `[SCREENSHOT PLACEHOLDER]`
9. Jenkins stages — `[SCREENSHOT PLACEHOLDER]`
10. Docker image/container — `[SCREENSHOT PLACEHOLDER]`
11. Kubernetes pods/service/browser — `[SCREENSHOT PLACEHOLDER]`

## GitHub collaboration evidence

Insert one evidence subsection for each member. Each subsection must show the member's own GitHub identity, feature branch, at least two commits, pull request, linked ERS issue, review comment, response and merged result.

Member 1 evidence: `[SCREENSHOT PLACEHOLDER]`

Member 2 evidence: `[SCREENSHOT PLACEHOLDER]`

Member 3 evidence: `[SCREENSHOT PLACEHOLDER]`

Member 4 evidence: `[SCREENSHOT PLACEHOLDER]`

## Jira WBS and SDLC evidence

Insert screenshots of the ERS project, six epics, the Epic to Story to Task hierarchy, story acceptance criteria, assignees, story points, sprint board and issue history. Add one traceability example showing a Jira story linked to a GitHub issue, branch, pull request, Jenkins build, Docker tag and Kubernetes rollout.

Jira project: `[SCREENSHOT PLACEHOLDER]`

WBS hierarchy: `[SCREENSHOT PLACEHOLDER]`

Sprint board: `[SCREENSHOT PLACEHOLDER]`

SDLC traceability: `[SCREENSHOT PLACEHOLDER]`

## Story mapping and Planning Poker

Insert the complete story map with the Discover events, Manage events, Register, Receive confirmation, Manage attendance, and Deploy and maintain backbone. Show the three release slices.

Story map: `[SCREENSHOT PLACEHOLDER]`

Planning Poker participation with all four members: `[SCREENSHOT PLACEHOLDER]`

Initial estimates and discussion: `[SCREENSHOT PLACEHOLDER]`

Final consensus and Jira update: `[SCREENSHOT PLACEHOLDER]`

## AI usage validation

AI was used for architecture suggestions, code drafts, test ideas, documentation and UI refinement. The team validated generated output by running tests, reviewing authorization and registration rules, checking deployment manifests, and manually demonstrating the application. The complete activity log is maintained in `docs/ai-usage.md`.

## Limitations and future work

SQLite with one Kubernetes replica is sufficient for this classroom demonstration. A production deployment should use PostgreSQL, a managed secret store, real email delivery, HTTPS ingress, stronger audit logging and automated backups. The current Kubernetes PVC preserves data across normal pod replacement, but deleting the Minikube cluster deletes the local demonstration data.

## Conclusion

The project demonstrates a working, modular event registration workflow and a reproducible path from story IDs through GitHub, Jenkins, Docker and Kubernetes. Submission work remaining is evidence collection, actual member records and external account/webhook setup.

## References

Add Flask, Python, Docker, Kubernetes, Jenkins, PlantUML documentation and the supplied ABL 1 brief.
