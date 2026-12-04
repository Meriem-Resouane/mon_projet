
pipeline {
    agent any

    stages {
        stage('Clonage') {
            steps {
      git branch: 'main', credentialsId: 'github-token', url: 'https://github.com/Meriem-Resouane/mon_projet.git'
            }
        }

        stage('Setup') {
            steps {
                sh '''
                python3 -m venv venv
                venv/bin/pip install --upgrade pip
                venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Tests unitaires') {
            steps {
                sh 'venv/bin/python -m pytest tests/'
            }
        }

        stage('SAST - Bandit') {
            steps {
                sh 'venv/bin/bandit -r src/ -ll'
            }
        }

        stage('Secrets Scan - Gitleaks') {
            steps {
                sh 'gitleaks detect -s . -v'
            }
        }

        stage('Docker Build + Scan') {
            steps {
                sh '''
                docker build -t mon_app:latest .
                trivy image mon_app:latest
                '''
            }
        }
        stage('DAST - OWASP ZAP') {
            steps {
                sh '''
                nohup venv/bin/python src/app.py > app.log 2>&1 &
                echo $! > app.pid
                sleep 5
                curl -sf http://127.0.0.1:5000 || (cat app.log; exit 1)
                chmod 777 .
                docker run --rm --network host -v $(pwd):/zap/wrk:rw \
                  ghcr.io/zaproxy/zaproxy:stable \
                  zap-baseline.py -t http://127.0.0.1:5000 -r zap_report.html || true
                kill $(cat app.pid) || true
                '''
            }
        }
       stage('Clean') {
            steps {
                sh 'rm -rf venv'
            }
        }
    }

    post {
        success {
            echo "Pipeline DevSecOps réussi"
        }
        failure {
            echo "Pipeline échoué - faille détectée"
        }
    }
}
