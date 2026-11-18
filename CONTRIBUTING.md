# Contributing

Use `main` for submission-ready code, `develop` for integration, and `feature/ERS-x-name` for work. Begin commits and PR titles with the story ID.

```bash
git clone <repo-url>
cd department-event-registration
git checkout develop
git checkout -b feature/ERS-5-registration-rules
git add .
git commit -m "ERS-5: enforce seat and duplicate rules"
git push -u origin feature/ERS-5-registration-rules
```

Open a PR into `develop`, link Jira, request one review, pass Jenkins, and merge. Suggested branches are `feature/ERS-1-auth`, `feature/ERS-3-events`, `feature/ERS-5-registration`, and `feature/ERS-7-admin-devops`. Never commit passwords, `.env`, databases or Kubernetes secrets.
