# Jenkins Setup and CI/CD Pipeline

## 1. Jenkins Environment

- Jenkins URL: http://localhost:8081
- Jenkins Version: 2.580.3
- Pipeline Job: `ERS-Pipeline`
- Agent Name: `ers-windows-docker`
- Agent Workspace: `C:\Jenkins\agent`
- Java: Eclipse Temurin 21
- Docker Desktop: Windows host with Linux containers
- Kubernetes: Local Minikube cluster

The Jenkins controller manages the pipeline, while build and deployment operations execute on the Windows agent.

## 2. Pipeline Configuration

- Repository: https://github.com/satyakamvats/spm
- Branch configured: `*/main`
- Pipeline script: `Jenkinsfile`
- Build trigger: SCM polling

## 3. Jenkins Credentials

| Credential ID | Purpose |
|---|---|
| `dockerhub-creds` | Docker Hub authentication |
| `event-registration-secret-key` | Application secret key |

Credentials are stored in Jenkins Credentials rather than hardcoded in the repository.

## 4. Pipeline Stages

1. Checkout source code from GitHub.
2. Create Python virtual environment and install dependencies.
3. Run automated tests using pytest.
4. Publish JUnit test results and archive coverage output.
5. Build versioned and latest Docker images.
6. Push images to Docker Hub.
7. Configure Kubernetes application secrets.
8. Apply Kubernetes ConfigMap, PVC, Deployment and Service.
9. Verify deployment rollout.

## 5. Verified Execution

Jenkins Build #3 completed successfully.

Verified results:
- Python dependencies installed.
- Automated tests: 4 passed.
- JUnit test report generated.
- Coverage report generated and archived.
- Docker image built and pushed.
- Kubernetes resources applied.
- Deployment rollout successful.

Docker image:
`satyakamvats26/department-event-registration:v1.0.3`

## 6. Kubernetes Verification

The deployment was verified using:

```powershell
kubectl get pods -o wide
kubectl get deployments
kubectl get services
kubectl get pvc
```

The application deployment reached the Ready state, and its persistent volume claim was Bound.

## 7. Deployment Environment

The application is deployed to a local Minikube Kubernetes cluster running on the development machine. This demonstrates container orchestration and automated deployment, but is not a public-cloud deployment.

## 8. Troubleshooting

- Verify Docker Desktop is running before building images.
- Ensure the Windows Jenkins agent is connected.
- Verify Python, Docker and kubectl are available to the agent.
- Ensure Minikube is running before deployment.
- Check Jenkins credentials if Docker Hub authentication fails.
- Inspect pod logs and rollout status if Kubernetes deployment fails.

Useful commands:

```powershell
kubectl get pods
kubectl rollout status deployment/event-registration
kubectl logs deployment/event-registration
docker images
```