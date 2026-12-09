# Kubernetes deployment

Replace `YOUR_DOCKERHUB_USER` in `deployment.yaml`, create the secret from `secret.example.yaml`, and run:

```bash
minikube start
kubectl apply -f k8s/secret.example.yaml
kubectl apply -f k8s/pvc.yaml
kubectl apply -f k8s/
kubectl rollout status deployment/event-registration
minikube service event-registration
```

The PVC mounts at `/app/instance` and preserves the SQLite database across normal pod replacement. Keep one replica because SQLite is not a multi-writer production database.

For kind, load the image with `kind load docker-image IMAGE:TAG`, then apply the same manifests.
