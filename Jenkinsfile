pipeline {
 agent any
 options {
 skipDefaultCheckout(true)
 timestamps()
 }
 stages {
 stage('Checkout') {
 steps {
 checkout scm
 }
 }

     stage('Lint') {
 steps {
 sh '''
 set -eu
.venv/bin/python -m ruff check .
.venv/bin/python -m ruff format --check .
 '''
 }
 }
 stage('Test') {
 steps {
 sh '''
 set -eu
mkdir -p reports
.venv/bin/python -m pytest \\
--junitxml=reports/junit.xml \\
--cov=app \\
--cov-report=term-missing \\
--cov-report=html:reports/coverage
 '''
 }
 }
 }
 post {
 always {
 junit testResults: 'reports/junit.xml', allowEmptyResults:
true
 archiveArtifacts artifacts: 'reports/**',
allowEmptyArchive: true
 }
 success { echo 'Quality gates passed.' }
 failure { echo 'A quality gate failed; open its stage log.' }
 }

    }