# \# Software Requirements Specification

# 

# \## 1. Purpose

# 

# The Department Event Registration System enables students to discover department events and register for available seats. Organizers and administrators can manage events, monitor registrations and access attendee information.

# 

# \## 2. Functional Requirements

# 

# \### Authentication and Roles

# 1\. Students can create accounts and log in securely.

# 2\. The system protects role-specific actions using session and authorization checks.

# 

# \### Event Management

# 3\. Organizers can create and edit events.

# 4\. Organizers can browse, manage and cancel their events.

# 5\. Cancelled events remain visible but cannot accept registrations.

# 

# \### Registration

# 6\. Students can register for available events.

# 7\. The system rejects duplicate, late and full-capacity registrations.

# 8\. Students can unregister from events and receive feedback.

# 

# \### Notifications

# 9\. The system creates confirmation notifications for relevant registration actions.

# 10\. Students can view notifications with event information and timestamps.

# 

# \### Administration

# 11\. Organizers and administrators can view attendee information.

# 12\. Authorized users can export attendee information as a CSV file.

# 

# \### DevOps and Monitoring

# 13\. The system provides a health endpoint for availability checks.

# 14\. Automated tests verify application functionality.

# 15\. Jenkins builds and deploys a versioned Docker image to Kubernetes.

# 

# \## 3. Non-Functional Requirements

# 

# \- \*\*Security:\*\* Passwords are hashed; protected actions require session and role checks.

# \- \*\*Reliability:\*\* Database constraints and validation prevent duplicate registrations and invalid capacity.

# \- \*\*Usability:\*\* The interface provides clear feedback and supports common screen sizes.

# \- \*\*Maintainability:\*\* Application modules separate authentication, events, registration and administration.

# \- \*\*Portability:\*\* The application can run locally, in Docker and on Kubernetes.

# \- \*\*Testability:\*\* Automated tests cover normal workflows and important edge cases.

# 

# \## 4. Technology Stack

# 

# \- Backend: Python and Flask

# \- Database: SQLite

# \- Frontend: HTML, CSS and JavaScript

# \- Testing: pytest

# \- Containerization: Docker

# \- CI/CD: Jenkins

# \- Orchestration: Kubernetes using Minikube for local deployment

