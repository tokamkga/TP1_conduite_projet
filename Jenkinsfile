pipeline {
    agent any

    environment {
        DOCKERHUB_USER    = 'mon_nom_dockerhub'          // Remplacer par votre username DockerHub
        IMAGE_NAME        = 'mon_nom-flask-app'
        DOCKERHUB_CREDS   = 'dockerhub-credentials'      // ID des credentials Jenkins
        GITHUB_REPO_URL   = 'https://github.com/mon_nom/mon-repo.git' // Remplacer par votre repo
    }

    stages {

        stage('Clonage') {
            steps {
                echo '📥 Clonage du dépôt GitHub...'
                git branch: 'main', url: "${GITHUB_REPO_URL}"
                echo '✅ Clonage terminé.'
            }
        }

        stage('Image') {
            steps {
                echo '🔨 Construction de l\'image Docker...'
                sh """
                    docker build -t ${IMAGE_NAME}:latest .
                    docker tag ${IMAGE_NAME}:latest ${DOCKERHUB_USER}/${IMAGE_NAME}:latest
                    docker tag ${IMAGE_NAME}:latest ${DOCKERHUB_USER}/${IMAGE_NAME}:${BUILD_NUMBER}
                """
                echo '✅ Image construite avec succès.'
            }
        }

        stage('Publication') {
            steps {
                echo '🚀 Publication de l\'image sur DockerHub...'
                withCredentials([usernamePassword(
                    credentialsId: "${DOCKERHUB_CREDS}",
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_PASS'
                )]) {
                    sh """
                        echo "$DOCKER_PASS" | docker login -u "$DOCKER_USER" --password-stdin
                        docker push ${DOCKERHUB_USER}/${IMAGE_NAME}:latest
                        docker push ${DOCKERHUB_USER}/${IMAGE_NAME}:${BUILD_NUMBER}
                    """
                }
                echo '✅ Image publiée sur DockerHub.'
            }
        }
    }

    post {
        success {
            echo """
            ✅ Pipeline terminé avec succès !
            Image disponible : https://hub.docker.com/r/${DOCKERHUB_USER}/${IMAGE_NAME}
            """
        }
        failure {
            echo '❌ Le pipeline a échoué. Vérifiez les logs ci-dessus.'
        }
        always {
            // Nettoyage : supprimer les images locales pour libérer l'espace
            sh 'docker rmi ${IMAGE_NAME}:latest || true'
            sh 'docker rmi ${DOCKERHUB_USER}/${IMAGE_NAME}:latest || true'
        }
    }
}
