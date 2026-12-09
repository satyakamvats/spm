# Jenkins Setup for ABL 1

Jenkins is run in Docker with the official JDK 21 image. This avoids a host Java-version dependency and keeps the CI/CD environment reproducible.

## Start Jenkins

From the repository root, run `docker compose -f docker-compose.jenkins.yml build`, then `docker compose -f docker-compose.jenkins.yml up -d`, then `docker logs ers-jenkins`.

Open `http://localhost:8081`. Retrieve the initial password with `docker exec ers-jenkins bash -c "cat /var/jenkins_home/secrets/initialAdminPassword"`.

## Plugins

Install Pipeline, Git, GitHub Integration, Credentials Binding, JUnit and HTML Publisher. Docker Pipeline may also be installed for improved Docker UI integration.

## Credentials and job

1. Create a username/password credential with ID `dockerhub-creds`.
2. Set the Jenkins global variable `DOCKERHUB_USERNAME` to the Docker Hub namespace.
3. Create a Pipeline job from the GitHub repository.
4. Set the script path to `Jenkinsfile`.
5. Use the `develop` branch for integration builds.
6. Enable GitHub hook trigger for GITScm polling.

The controller container does not mount the Docker socket and does not run as root. Pipeline work runs on a labeled Windows agent named `ers-windows-docker`, which uses the normal user's Docker Desktop, Python and kubectl permissions.

## GitHub webhook

In GitHub, open Settings, Webhooks, Add webhook. Set the Jenkins webhook URL, choose application/json, enable push and pull-request events, and save. The Jenkins job must have the GitHub hook trigger enabled.

## Pipeline stages

The pipeline shows Checkout, Install/Build, Test, Docker Build, Push to Docker Hub and Deploy. The image tag is `v1.0.<BUILD_NUMBER>`.

Run Checkout, Install/Build and Test first. Enable Docker Build, Push and Deploy after the credentials and agent access are confirmed.

## Troubleshooting

- If Docker permission fails, restart Docker Desktop and recreate the Jenkins container.
- If kubectl cannot reach Minikube, verify the mounted kubeconfig and that the cluster is running.
- If a Docker socket mount is unavailable on a particular Windows installation, run Jenkins with a dedicated Docker-capable agent and document that agent in the report.
