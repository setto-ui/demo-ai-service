pipeline {
  agent any
  environment {
    IMAGE = "demo-ai-service"
    TAG   = "${env.BUILD_NUMBER}"
  }
  stages {
    stage('Checkout') {
      steps { checkout scm }
    }
    stage('Test') {
      steps {
        sh '''
          python3 -m venv .venv
          . .venv/bin/activate
          pip install -r requirements.txt
          pytest -q
        '''
      }
    }
    stage('Build image') {
      steps { sh 'docker build -t $IMAGE:$TAG .' }
    }
    stage('Deploy dev/test') {
      steps {
        sh '''
          IMAGE_TAG=$TAG docker compose -f docker-compose.dev.yml up -d
          sleep 5
          curl -fs http://localhost:8100/health
        '''
      }
    }
    stage('Approve production') {
      steps { input message: 'Deploy lên production?' }
    }
    stage('Deploy production') {
      steps { echo 'TODO: thêm lệnh deploy production' }
    }
  }
  post {
    failure { echo 'Pipeline lỗi: xem log ở stage bị đỏ' }
  }
}
