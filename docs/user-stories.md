# ABL 2 Compatible Backlog Seed

These stories are prepared for later Jira import; ABL 2 planning is not performed in this activity.

| Epic | ID | User story | Acceptance criteria | Points |
|---|---|---|---|---:|
| Auth | ERS-1 | As a student, I can sign up and log in | Valid account works; weak password and duplicate email are rejected | 3 |
| Auth | ERS-2 | As a system, I protect role-specific actions | Unauthenticated users are redirected; wrong roles are denied | 3 |
| Event Management | ERS-3 | As an organizer, I can create and edit an event | Required fields, positive seats and valid deadline are enforced | 5 |
| Event Management | ERS-4 | As an organizer, I can cancel an event | Cancelled event is visible and cannot accept registrations | 3 |
| Registration | ERS-5 | As a student, I can register for an event | One registration per student; deadline and seat limit are enforced | 5 |
| Registration | ERS-6 | As a student, I can unregister and get confirmation | Registration is removed and confirmation notification exists | 3 |
| Admin Dashboard | ERS-7 | As an organizer/admin, I can view attendees and export CSV | Only owner/admin can view; CSV has name, email and timestamp | 5 |
| DevOps | ERS-8 | As a team, I can build, test and deploy the service | Jenkins publishes reports, versioned image and Kubernetes rollout | 5 |

Suggested task decomposition: analysis, route/model implementation, template/UI, unit tests, API tests, Docker, Jenkins, Kubernetes, screenshots and report editing.
