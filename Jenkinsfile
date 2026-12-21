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
          pytest -v -ra --tb=short
        '''
      }
    }
    stage('Eval') {
      steps {
        sh '''
          . .venv/bin/activate
          python evaluate.py
        '''
      }
      post {
        always { archiveArtifacts artifacts: 'metrics.json', allowEmptyArchive: true }
      }
    }
    stage('Build image') {
      steps { sh 'docker build -t $IMAGE:$TAG .' }
    }
    stage('Deploy dev/test') {
      when {
        anyOf { branch 'dev'; branch 'main' }
      }
      steps {
        sh '''
          docker rm -f ai-service-dev || true
          docker run -d --name ai-service-dev -p 8100:8000 \
            --env-file .env.dev $IMAGE:$TAG
          sleep 5
          docker exec ai-service-dev python -c \
            "import urllib.request; print(urllib.request.urlopen('http://localhost:8000/health').read())"
        '''
      }
    }
    stage('Approve production') {
      when { branch 'main' }
      steps { input message: 'Deploy lên production?' }
    }
    stage('Deploy production') {
      when { branch 'main' }
      steps { echo 'TODO: thêm lệnh deploy production' }
    }
  }
  post {
    failure {
      withCredentials([
        string(credentialsId: 'tg-token', variable: 'TOKEN'),
        string(credentialsId: 'tg-chat-ci', variable: 'CHAT')
      ]) {
        sh '''
          MSG="❌ $JOB_NAME lỗi
Build: #$BUILD_NUMBER
Nhánh: $BRANCH_NAME
Log: $BUILD_URL"
          curl -s -X POST "https://api.telegram.org/bot$TOKEN/sendMessage" \
            -d chat_id="$CHAT" --data-urlencode text="$MSG"; echo
        '''
      }
    }
  }
}
