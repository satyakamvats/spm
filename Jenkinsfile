pipeline {
  agent { label 'ers-windows-docker' }

  environment {
    REPOSITORY = 'https://github.com/satyakamvats/spm.git'
    IMAGE = 'satyakamvats26/department-event-registration'
    VERSION = "v1.0.${BUILD_NUMBER}"
  }

  stages {
    stage('Checkout') {
      steps {
        checkout([
          $class: 'GitSCM',
          branches: [[name: '*/main']],
          userRemoteConfigs: [[url: env.REPOSITORY]],
          extensions: [[$class: 'CleanBeforeCheckout']]
        ])
      }
    }

    stage('Install/Build') {
      steps {
        bat 'python -m venv .venv'
        bat '.venv\\Scripts\\python.exe -m pip install --upgrade pip'
        bat '.venv\\Scripts\\python.exe -m pip install -r requirements.txt'
      }
    }

    stage('Test') {
      steps {
        bat '.venv\\Scripts\\python.exe -m pytest --junitxml=test-results.xml --cov=app --cov-report=xml'
      }
      post {
        always {
          junit testResults: 'test-results.xml', allowEmptyResults: true
          archiveArtifacts artifacts: 'coverage.xml', allowEmptyArchive: true
        }
      }
    }

    stage('Docker Build') {
      steps {
        bat 'docker build -t %IMAGE%:%VERSION% -t %IMAGE%:latest .'
      }
    }

    stage('Push to Docker Hub') {
      steps {
        withCredentials([usernamePassword(credentialsId: 'dockerhub-creds', usernameVariable: 'DOCKER_USER', passwordVariable: 'DOCKER_PASS')]) {
          bat '''
            @echo off
            echo %DOCKER_PASS%| docker login --username %DOCKER_USER% --password-stdin
            if errorlevel 1 exit /b 1
            docker push %IMAGE%:%VERSION%
            if errorlevel 1 exit /b 1
            docker push %IMAGE%:latest
            docker logout
          '''
        }
      }
    }

    stage('Deploy') {
      steps {
        withCredentials([string(credentialsId: 'event-registration-secret-key', variable: 'APP_SECRET')]) {
          powershell '''
            $ErrorActionPreference = 'Stop'
            kubectl create secret generic event-registration-secret `
              --from-literal="SECRET_KEY=$env:APP_SECRET" `
              --dry-run=client -o yaml | kubectl apply -f -
            kubectl apply -f k8s/configmap.yaml
            kubectl apply -f k8s/pvc.yaml
            kubectl apply -f k8s/deployment.yaml
            kubectl set image deployment/event-registration "web=$($env:IMAGE):$($env:VERSION)"
            kubectl rollout status deployment/event-registration --timeout=120s
          '''
        }
      }
    }
  }

  post {
    always {
      archiveArtifacts artifacts: 'coverage.xml', allowEmptyArchive: true
      deleteDir()
    }
  }
}
