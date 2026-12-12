# ABL 1 Report – Department Event Registration System

**Siddaganga Institute of Technology**  
**Department of Computer Science and Engineering**  
**Software Engineering and Project Management**  
**Activity Based Learning (ABL)**  
**Academic Year: 2026–27**

## 1. Introduction

The Department Event Registration System is a micro-project developed to demonstrate an end-to-end software development and delivery lifecycle. The system provides a centralized platform where students can browse department events and register for them, while administrators and organizers can manage events and attendee information.

The project combines application development with software engineering and DevOps practices. Git and GitHub are used for version control and collaboration, pytest for automated testing, Jenkins for continuous integration and delivery, Docker for containerization, and Kubernetes for deployment.

The same application baseline is used for ABL 2 planning and tracking through Jira.

## 2. Project Objectives

- Develop a functional department event registration application.
- Provide authentication and role-based access.
- Allow authorized users to create and manage events.
- Allow students to browse events and register.
- Validate registration rules such as duplicate registration, capacity and deadlines.
- Maintain attendee and notification information.
- Use GitHub for version control and collaboration.
- Automate testing and deployment using Jenkins, Docker and Kubernetes.
- Apply SDLC planning and tracking practices through Jira.

## 3. Technical Details

The application uses Flask with SQLite and server-rendered HTML. Its modules separate authentication, event management, registration and administration.

Passwords are stored using password hashing. SQLite stores application records, including users, events, registrations and notifications. Registration validation checks relevant conditions before creating a registration.

Automated tests are executed using pytest. Jenkins checks out the repository, installs dependencies, executes tests, generates test and coverage reports, builds a Docker image and pushes it to Docker Hub. The pipeline also applies Kubernetes configuration and deploys the application to the local Minikube cluster.

## 4. Development and DevOps Workflow

1. Application development and testing.
2. Source-code management using Git and GitHub.
3. Feature branches and pull requests for changes.
4. Automated testing through pytest.
5. Jenkins pipeline execution.
6. Docker image creation and publishing.
7. Kubernetes deployment through Minikube.
8. Verification of deployment resources and application availability.

## 5. Results and Demonstration Evidence

Insert genuine screenshots for the following:

1. GitHub repository and branches — `[SCREENSHOT PLACEHOLDER]`
2. Signup and login — `[SCREENSHOT PLACEHOLDER]`
3. Event browsing — `[SCREENSHOT PLACEHOLDER]`
4. Event creation — `[SCREENSHOT PLACEHOLDER]`
5. Successful registration — `[SCREENSHOT PLACEHOLDER]`
6. Registration validation — `[SCREENSHOT PLACEHOLDER]`
7. Attendee list and CSV export — `[SCREENSHOT PLACEHOLDER]`
8. Pytest results — `[SCREENSHOT PLACEHOLDER]`
9. Jenkins pipeline — `[SCREENSHOT PLACEHOLDER]`
10. Docker image — `[SCREENSHOT PLACEHOLDER]`
11. Kubernetes pods and service — `[SCREENSHOT PLACEHOLDER]`

## 6. GitHub Collaboration Evidence

Document each actual team member's contribution separately. Include their GitHub identity, branch, commits, pull requests, linked issues and reviews where available.

### Member 1
`[ADD ACTUAL NAME, USN, GITHUB ID AND CONTRIBUTIONS]`

### Member 2
`[ADD ACTUAL NAME, USN, GITHUB ID AND CONTRIBUTIONS]`

### Member 3
`[ADD ACTUAL NAME, USN, GITHUB ID AND CONTRIBUTIONS]`

Do not include commits, reviews or merges that did not occur. Include screenshots or links that verify the recorded contributions.

## 7. Jira Work Breakdown Structure and SDLC Evidence

The Jira project is used to organize the project into six epics, ten user stories and twenty subtasks.

The project was planned across two sprints:

- **Sprint 1 – Core Application:** 29 November to 5 December 2026; ERS-1 to ERS-4; 14 story points.
- **Sprint 2 – Integration and Deployment:** 6 December to 12 December 2026; ERS-5 to ERS-10; 26 story points.

Total planned effort: 40 story points.

Insert the following evidence:

- Jira project and epics — `[SCREENSHOT PLACEHOLDER]`
- Epic, story and subtask hierarchy — `[SCREENSHOT PLACEHOLDER]`
- Sprint board — `[SCREENSHOT PLACEHOLDER]`
- Acceptance criteria and story estimates — `[SCREENSHOT PLACEHOLDER]`
- Jira-to-GitHub-to-Jenkins traceability — `[SCREENSHOT PLACEHOLDER]`

## 8. User Story Mapping and Estimation

The Department Event Registration System story map contains these activities:

1. Access and Discover
2. Manage Events
3. Register
4. Receive Confirmation
5. Manage Attendance
6. Deploy and Maintain

The story map is maintained at `docs/diagrams/user-story-map.drawio`.

Insert the actual story map and available estimation evidence:

- Story map — `[SCREENSHOT PLACEHOLDER]`
- Recorded story estimates — `[SCREENSHOT PLACEHOLDER]`
- Team estimation discussion, if conducted — `[SCREENSHOT PLACEHOLDER]`

The Jira story-point values represent the estimates recorded in the project backlog. Describe Planning Poker as a team activity only if the team actually conducted it.

## 9. AI Usage and Validation

AI assistance was used for development suggestions, code drafts, test ideas and documentation. Generated suggestions were treated as drafts and validated through code review, application testing and deployment checks.

The AI usage record is maintained in `docs/ai-usage.md`.

## 10. Limitations and Future Enhancements

The current project uses SQLite and a local Minikube Kubernetes cluster for classroom demonstration. Future improvements could include PostgreSQL, managed secret storage, email notifications, HTTPS ingress, stronger audit logging and automated backups.

The current deployment demonstrates Kubernetes-based application deployment locally; it should not be described as a public-cloud deployment.

## 11. Conclusion

The Department Event Registration System demonstrates a functional event registration workflow and an integrated software delivery process. The project combines application development, version control, automated testing, continuous integration, containerization and Kubernetes deployment.

The ABL 2 work extends the same application baseline through Jira-based project planning, user stories, subtasks, sprint organization and SDLC traceability.

## 12. References

- Flask documentation
- Python documentation
- Git and GitHub documentation
- pytest documentation
- Jenkins documentation
- Docker documentation
- Kubernetes documentation
- PlantUML documentation
- Supplied ABL activity brief