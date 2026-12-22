pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build') {
            steps {
                echo 'Checking python application'
                bat '"C:\\Users\\jeevi\\AppData\\Local\\Microsoft\\WindowsApps\\python.exe" -m py_compile app.py'
            }
        }

        stage('Test') {
            steps {
                echo 'Executing automated tests'
                bat '"C:\\Users\\jeevi\\AppData\\Local\\Microsoft\\WindowsApps\\python.exe" -m unittest app'
            }
        }
    }

    post {
        success {
            echo 'CI pipeline completed successfully'
        }
        failure {
            echo 'CI pipeline failed'
        }
    }
}
