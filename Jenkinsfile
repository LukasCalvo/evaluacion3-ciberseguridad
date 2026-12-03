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
        stage('Security Test') {
            steps {
                script {
                    int zapStatus = sh(
                        returnStatus: true,
                        script: '''
                            report_dir="$PWD/zap-reports/$BUILD_NUMBER"
                            install -d -m 2775 "$report_dir"

                            docker run --rm \
                              --network ev3-flask_default \
                              --group-add "$(stat -c %g "$report_dir")" \
                              -v "$report_dir:/zap/wrk:rw" \
                              ghcr.io/zaproxy/zaproxy:stable \
                              zap-baseline.py -t http://app:5000/ -r zap-report.html
                        '''
                    )

                    archiveArtifacts(
                        artifacts: "zap-reports/${env.BUILD_NUMBER}/zap-report.html",
                        allowEmptyArchive: true
                    )

                    if (zapStatus == 2) {
                        unstable('ZAP termino con advertencias. Revisar el informe.')
                    } else if (zapStatus != 0) {
                        error("ZAP termino con codigo ${zapStatus}. Revisar la consola.")
                    }
                }
            }
        }
    }
}
