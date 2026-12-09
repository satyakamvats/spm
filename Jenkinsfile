pipeline {
  agent { label 'ers-windows-docker' }
  environment {
    IMAGE = "${DOCKERHUB_USERNAME}/department-event-registration"
    VERSION = "v1.0.${BUILD_NUMBER}"
  }
  stages {
    stage('Checkout') { steps { checkout scm } }
    stage('Install/Build') { steps { sh 'python3 -m venv .venv && . .venv/bin/activate && python -m pip install --upgrade pip && pip install -r requirements.txt' } }
    stage('Test') { steps { sh '. .venv/bin/activate && python -m pytest --junitxml=test-results.xml --cov=app --cov-report=xml' }; post { always { junit 'test-results.xml'; archiveArtifacts artifacts: 'coverage.xml', allowEmptyArchive: true } } }
    stage('Docker Build') { steps { sh 'docker build -t $IMAGE:$VERSION -t $IMAGE:latest .' } }
    stage('Push to Docker Hub') { steps { withCredentials([usernamePassword(credentialsId: 'dockerhub-creds', usernameVariable: 'DOCKER_USER', passwordVariable: 'DOCKER_PASS')]) { sh 'echo "$DOCKER_PASS" | docker login -u "$DOCKER_USER" --password-stdin && docker push $IMAGE:$VERSION && docker push $IMAGE:latest' } } }
    stage('Deploy') { steps { sh 'kubectl apply -f k8s/configmap.yaml -f k8s/pvc.yaml -f k8s/secret.example.yaml -f k8s/deployment.yaml && kubectl set image deployment/event-registration web=$IMAGE:$VERSION && kubectl rollout status deployment/event-registration --timeout=120s' } }
  }
  post { always { deleteDir() } }
}
