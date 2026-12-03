// Basado en la guía 3.3.3 Desarrollo Deploy DM, páginas 5 y 6.
pipeline {
    agent any
    options {
        disableConcurrentBuilds()
    }

    stages {
        stage('Build') {
            steps {
                sh 'docker build -t ev3-flask:local .'
            }
        }

        stage('Test') {
            steps {
                sh 'docker run --rm ev3-flask:local python -m unittest -v test_app'
            }
        }

        stage('Analyze') {
            steps {
                sh 'docker run --rm ev3-flask:local python -m py_compile app.py'
            }
        }

        stage('Dependency Management') {
            steps {
                sh 'docker run --rm ev3-flask:local python -m pip check'
                sh 'docker run --rm ev3-flask:local python -m pip list'
            }
        }

        stage('Deploy') {
            steps {
                sh 'docker compose up -d --wait --wait-timeout 60'
                sh 'docker compose ps'
            }
        }
    }
}
