pipeline {
    agent any

    stages {
        stage('Build and Test') {
            steps {
                script {
                    echo "Building and testing branch: ${env.GIT_BRANCH}"
                    sh 'docker-compose build'  // Construir la imagen
                    sh 'docker-compose run test'  // Ejecutar pruebas
                }
            }
        }
        stage('SonarQube Analysis') {
            steps {
                script {
                    echo "Running SonarQube analysis for branch: ${env.GIT_BRANCH}"
                    sh 'sonar-scanner -Dsonar.projectKey=my_project_key -Dsonar.sources=source -Dsonar.host.url=http://sonarqube:9000'
                }
            }
        }
        stage('Trivy Scan') {
            steps {
                script {
                    echo "Running Trivy scan for branch: ${env.GIT_BRANCH}"
                    sh 'trivy image --exit-code 1 --severity HIGH,CRITICAL my_docker_image:latest'
                }
            }
        }
        stage('Image Build, Sign, and Push') {
            steps {
                script {
                    echo "Building, signing, and pushing Docker image for branch: ${env.GIT_BRANCH}"
                    sh 'docker build -t my_docker_image:latest .'
                    sh 'docker push my_docker_image:latest'
                    // Aquí podrías agregar comandos para firmar la imagen
                }
            }
        }
        stage('Deploy Container to Dev') {
            steps {
                script {
                    echo "Deploying Docker image to development environment for branch: ${env.GIT_BRANCH}"
                    sh 'docker-compose up -d'  // Desplegar el contenedor
                }
            }
        }
    }

    post {
        always {
            echo "Cleaning up..."
            sh 'docker-compose down'  // Limpiar contenedores
        }
        success {
            echo "Pipeline completed successfully!"
        }
        failure {
            echo "Pipeline failed. Check the logs for details."
        }
    }
}