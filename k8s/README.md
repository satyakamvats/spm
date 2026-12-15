# Kubernetes deployment

The project is deployed to Docker Desktop Kubernetes using the `docker-desktop` context. The Jenkins pipeline creates the real secret securely; do not apply `secret.example.yaml`.

For a manual deployment, replace `YOUR_DOCKERHUB_USER` in `deployment.yaml`, create the secret from a local environment variable, and run:

```bash
kubectl config use-context docker-desktop
kubectl create secret generic event-registration-secret --from-literal=SECRET_KEY="your-random-secret" --dry-run=client -o yaml | kubectl apply -f -
kubectl apply -f k8s/pvc.yaml
kubectl apply -f k8s/
kubectl rollout status deployment/event-registration
kubectl get nodes
```

The PVC mounts at `/app/instance` and preserves the SQLite database across normal pod replacement. Keep one replica because SQLite is not a multi-writer production database.

Docker Desktop Kubernetes uses the Docker engine image store, so the Docker Hub image can be pulled directly by the deployment. Keep one replica because SQLite is not a multi-writer production database.
