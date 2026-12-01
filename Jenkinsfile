pipeline {
    agent any

    options {
        timestamps()
        timeout(time: 20, unit: 'MINUTES')
    }

    parameters {
        choice(name: 'SUITE', choices: ['smoke', 'ui', 'sql', 'all'], description: 'Which tests to run')
        string(name: 'BASE_URL', defaultValue: 'https://the-internet.herokuapp.com', description: 'Application under test')
    }

    environment {
        BASE_URL = "${params.BASE_URL}"
    }

    stages {
        stage('Setup') {
            steps {
                sh 'python3 -m venv venv'
                sh '. venv/bin/activate && pip install -r requirements.txt'
                sh '. venv/bin/activate && playwright install --with-deps chromium'
            }
        }

        stage('Test') {
            steps {
                script {
                    def marker = params.SUITE == 'all' ? '' : "-m ${params.SUITE}"
                    sh ". venv/bin/activate && pytest ${marker}"
                }
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'reports/**, screenshots/**', allowEmptyArchive: true
        }
        failure {
            echo 'Tests failed - open the archived HTML report and screenshots.'
        }
    }
}
