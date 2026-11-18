# Jenkins setup

Install Pipeline, Git, GitHub Integration, Credentials Binding, JUnit and HTML Publisher plugins. Create a Pipeline job from GitHub with script path `Jenkinsfile`.

Add username/password credential ID `dockerhub-creds`; set `DOCKERHUB_USERNAME` to the Docker Hub namespace. The Jenkins agent needs Docker and kubectl access. Configure a GitHub repository webhook for push and pull_request events and enable the GitHub hook trigger. First run through Test only; add Docker/Kubernetes credentials before enabling deployment.
