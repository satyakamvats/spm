# Windows Jenkins build agent

The Docker Jenkins container is the controller. Create a separate Windows agent so Docker and kubectl run with the normal Windows user's permissions.

## Prepare the agent

Run Administrator PowerShell if Java 21 is not installed:

```powershell
choco install temurin21 -y
```

Verify that the agent machine has `java`, `python`, `docker` and `kubectl` on PATH. Start Docker Desktop and verify Minikube is running.

## Create the Jenkins node

In Jenkins:

1. Open Manage Jenkins, Nodes, New Node.
2. Name it `ers-windows-docker`.
3. Select Permanent Agent.
4. Add label `ers-windows-docker`.
5. Choose Launch agents via WebSocket.
6. Save the node.
7. Copy the generated agent command from the node page.

Create a folder such as `C:\jenkins-agent`, download `agent.jar` from the node page, and run the generated command from that folder. Keep the agent terminal running during the build.

The `Jenkinsfile` deliberately targets this label. This keeps the controller unprivileged and gives Docker Build, Docker Push and Kubernetes Deploy access only to the build agent that needs it.
