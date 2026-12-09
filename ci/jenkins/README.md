# Jenkins in Docker

Run these commands from the repository root in PowerShell:

```powershell
docker compose -f docker-compose.jenkins.yml build
docker compose -f docker-compose.jenkins.yml up -d
docker logs ers-jenkins
```

Open `http://localhost:8081`. Retrieve the first administrator password with:

```powershell
docker exec ers-jenkins bash -c "cat /var/jenkins_home/secrets/initialAdminPassword"
```

Install the suggested plugins plus Pipeline, GitHub Integration, Credentials Binding, JUnit and HTML Publisher. Create a Pipeline job pointing to the GitHub repository and `Jenkinsfile`.

Create a Jenkins username/password credential with ID `dockerhub-creds`. Configure `DOCKERHUB_USERNAME` as a Jenkins global environment variable. The controller container does not mount the Docker socket and does not run as root. Pipeline work runs on a labeled Windows agent named `ers-windows-docker`, which uses the normal user's Docker Desktop, Python and kubectl permissions.

The pipeline first validates Checkout, Install/Build and Test. Enable Docker Build, Push to Docker Hub and Deploy after Docker Hub credentials and Kubernetes access are verified.
