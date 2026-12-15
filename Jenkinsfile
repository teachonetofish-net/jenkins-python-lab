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
 stage('Inspect Python') {
 steps {
 sh '''
 set -eu
printf 'User: '; id -un
printf 'Workspace: %s\\n' "$WORKSPACE"
command -v python3
python3 --version
 '''
 }
 }
  stage('Install') {
    steps {
        sh '''
        set -eu
        python3 -m venv .venv
        .venv/bin/python -m pip install --upgrade pip
        if [ -f requirements.txt ]; then
        .venv/bin/python -m pip install -r requirements.txt
        fi
        '''
    }
 }
    stage('Smoke test') {
        steps {
        sh '.venv/bin/python smoke.py'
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