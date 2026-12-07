pipeline {
    agent any

    environment {
        DOCKER_BIN = 'C:\\Users\\DELL\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin'
        DOCKER_IMAGE = 'devanshisahu/temp-converter-app'
        CONTAINER_NAME = 'jenkins-temp-app'
    }

    stages {
        stage('1. GitHub Source Code Checkout') {
            steps {
                checkout scm
                bat 'git status'
            }
        }

        stage('2. Python Code Validation') {
            steps {
                bat '''
                    set "PATH=%DOCKER_BIN%;%PATH%"
                    docker --version
                    docker run --rm -v "%WORKSPACE%:/app" -w /app python:3.11-slim sh -c "python --version && python -m py_compile app.py && python -c 'import app; assert app.c_to_f(25) == 77.0; assert app.f_to_c(77) == 25.0; assert app.c_to_k(25) == 298.15; print(77.0, 25.0, 298.15)'"
                '''
            }
        }

        stage('3. Docker Image Build') {
            steps {
                bat '''
                    set "PATH=%DOCKER_BIN%;%PATH%"
                    docker build -t %DOCKER_IMAGE%:%BUILD_NUMBER% -t %DOCKER_IMAGE%:latest .
                    docker images %DOCKER_IMAGE%
                '''
            }
        }

        stage('4. Docker Image Push to Docker Hub') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-creds',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_PASS'
                )]) {
                    bat '''
                        set "PATH=%DOCKER_BIN%;%PATH%"
                        echo %DOCKER_PASS%| docker login -u %DOCKER_USER% --password-stdin
                        docker push %DOCKER_IMAGE%:%BUILD_NUMBER%
                        docker push %DOCKER_IMAGE%:latest
                    '''
                }
            }
        }

        stage('5. Application Deployment') {
            steps {
                bat '''
                    set "PATH=%DOCKER_BIN%;%PATH%"
                    docker rm -f %CONTAINER_NAME% 2>nul
                    docker run -d --name %CONTAINER_NAME% -p 8085:8080 -e APP_USER=devanshi -e APP_ENV=jenkins-prod %DOCKER_IMAGE%:%BUILD_NUMBER%
                '''
            }
        }

        stage('6. Build Verification') {
            steps {
                bat '''
                    set "PATH=%DOCKER_BIN%;%PATH%"
                    ping -n 5 127.0.0.1 > nul
                    docker ps --filter "name=%CONTAINER_NAME%"
                    docker logs %CONTAINER_NAME%
                    curl.exe -f http://localhost:8085
                '''
            }
        }
    }

    post {
        success {
            echo "Pipeline succeeded! Build #${env.BUILD_NUMBER} is live at http://localhost:8085"
        }
        failure {
            echo "Pipeline failed! Inspect the stage logs in Jenkins Console Output."
        }
    }
}
