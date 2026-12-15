pipeline {
    agent any

   tools {
        maven 'Maven3.10.3' 
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/managedkaos/java-calculator.git'
            }
        }

        stage('Test') {
            steps {
                sh 'mvn clean test'
            }
        }

        stage('Package') {
            steps {
                sh 'mvn package'
            }
        }
    }

    post {
        always {
            junit '**/target/surefire-reports/*.xml'
        }
        success {
            archiveArtifacts artifacts: '**/target/calculator-1.0-SNAPSHOT.jar',
                             fingerprint: true
        }
    }
}