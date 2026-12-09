# ABL 2 Jira Execution Plan

ABL 2 uses the same Department Event Registration System baseline as ABL 1. This document is the working procedure for the 14-hour Jira activity.

## Jira project

- Project name: Department Event Registration System
- Project key: ERS
- Project type: Scrum
- Sprint: ERS MVP Sprint
- Workflow: Backlog, Selected for Development, In Progress, Code Review, Testing, Done
- Components: Auth, Event Management, Registration, Notifications, Admin Dashboard, DevOps

## Epics, stories and tasks

Create the six epics and import the stories/tasks from `docs/jira-backlog.csv`. Every story must contain acceptance criteria, priority, assignee, story points, definition of done, and links to the matching GitHub issue and pull request.

## WBS

The hierarchy is Project -> Epic -> User Story -> Task. The WBS screenshot must show all three levels and the assigned team members.

## Story map

Use the backbone: Discover events, Manage events, Register, Receive confirmation, Manage attendance, Deploy and maintain. Arrange stories below the backbone and mark three release slices: event discovery, complete registration, and deployed system.

## Planning Poker

All four members estimate stories with 1, 2, 3, 5, 8 and 13 point cards. Record the first estimates, discussion, final consensus and final Jira values. Capture evidence showing all participants.

## SDLC traceability

For each major story, connect Jira -> GitHub issue -> feature branch -> commit -> pull request -> review -> Jenkins build -> Docker tag -> Kubernetes rollout. Move the story through the configured workflow and capture history screenshots.
