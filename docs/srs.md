# Software Requirements Specification

## Purpose

The Department Event Registration System lets students discover department events and register for available seats. Organizers and faculty manage their own events; administrators can manage and audit all events.

## Functional requirements

1. A user can sign up as a student and log in securely.
2. Organizer/faculty and admin users can create, edit and cancel events.
3. Users can browse event title, description, venue, date, deadline and capacity.
4. A student can register once, unregister, and receive an in-app confirmation.
5. The system rejects registrations after the deadline, for cancelled events, or when seats are full.
6. Organizers/admins can view attendees and download a CSV export.
7. The health endpoint exposes service availability for deployment probes.

## Non-functional requirements

- Security: passwords are hashed; protected actions require a session and role check.
- Reliability: database uniqueness and validation prevent duplicate registrations and invalid capacity.
- Usability: the UI is responsive, simple, and gives actionable feedback.
- Maintainability: modules separate authentication, events, registration rules and administration.
- Portability: the app runs locally, in Docker Compose, and on Kubernetes.
- Testability: unit/API tests cover happy paths and edge cases.
