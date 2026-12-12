# ABL 2 Jira Execution Plan

## 1. Project Overview

- Project: Department Event Registration System
- Jira Project Key: ERS
- Project Type: Scrum
- Development Baseline: Department Event Registration System developed in ABL 1.
- Project Repository: https://github.com/satyakamvats/spm

ABL 2 focuses on applying Software Development Life Cycle (SDLC) planning and tracking practices using Jira.

## 2. Project Epics

The project backlog is organized into six epics:

1. Authentication and Roles
2. Event Management
3. Registration
4. Notifications
5. Admin Dashboard
6. DevOps and Release

## 3. Sprint Planning

### Sprint 1 — Core Application

Duration: 29 November 2026 – 5 December 2026

Goal: Complete authentication, authorization and core event management.

Stories:
- ERS-1: Signup and login
- ERS-2: Role authorization
- ERS-3: Create and edit events
- ERS-4: Browse and cancel events

Total: 14 Story Points

### Sprint 2 — Integration and Deployment

Duration: 6 December 2026 – 12 December 2026

Goal: Complete registration, notifications, administration, testing and deployment.

Stories:
- ERS-5: Register for an event
- ERS-6: Unregister and confirmation
- ERS-7: View confirmation notifications
- ERS-8: Attendee list and CSV export
- ERS-9: Automated tests and health check
- ERS-10: CI/CD deployment

Total: 26 Story Points

## 4. Work Breakdown Structure

The project follows this hierarchy:

Project → Epic → User Story → Subtask

The backlog contains:
- 6 Epics
- 10 User Stories
- 20 Subtasks

Each story is decomposed into smaller tasks to support implementation, testing and tracking.

## 5. Story Mapping

The Department Event Registration System User Story Map is maintained at:

`docs/diagrams/user-story-map.drawio`

The story map organizes work into six activities:
- Access and Discover
- Manage Events
- Register
- Receive Confirmation
- Manage Attendance
- Deploy and Maintain

Stories are arranged across the two sprint release slices.

## 6. Estimation and Prioritization

Story points are used to estimate relative effort.

| Story | Points |
|---|---:|
| ERS-1 | 3 |
| ERS-2 | 3 |
| ERS-3 | 5 |
| ERS-4 | 3 |
| ERS-5 | 5 |
| ERS-6 | 3 |
| ERS-7 | 3 |
| ERS-8 | 5 |
| ERS-9 | 5 |
| ERS-10 | 5 |
| **Total** | **40** |

These values represent the planned estimates recorded in Jira.

## 7. SDLC Traceability

The project uses the following traceability workflow:

Jira Story → GitHub Issue → Feature Branch → Commit → Pull Request → Review → Jenkins Build → Docker Image → Kubernetes Deployment

Relevant links and evidence should be maintained for each completed work item.

## 8. CI/CD and Deployment

The Jenkins pipeline is configured to:
1. Retrieve source code from GitHub.
2. Set up the Python environment and install dependencies.
3. Run automated tests and publish test reports.
4. Build a versioned Docker image.
5. Push the image to Docker Hub.
6. Apply Kubernetes configuration and deploy the application.
7. Verify the deployment rollout.

The project uses a local Minikube Kubernetes cluster for deployment.

## 9. Evidence to Maintain

- Jira project, epics and backlog screenshots.
- Sprint planning and sprint board screenshots.
- Story point estimation evidence.
- User Story Map.
- GitHub branches, commits and pull requests.
- Jenkins pipeline execution and test reports.
- Docker Hub image evidence.
- Kubernetes deployment, pod, service and PVC status.
- Application running in the deployed environment.

## 10. Project Backlog Source

The detailed backlog, acceptance criteria, priorities, assignees and task hierarchy are maintained in:

`docs/jira-backlog.csv`