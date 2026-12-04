pipeline {
    agent { label 'kind-local' }

    triggers { pollSCM('H/2 * * * *') }

    options {
        disableConcurrentBuilds()
        timeout(time: 15, unit: 'MINUTES')
    }

    stages {
        stage('Build image') {
            steps {
                script {
                    env.APP_IMAGE = "python-webapp:${sh(script: 'git rev-parse HEAD', returnStdout: true).trim()}"
                }
                sh 'docker build -t "$APP_IMAGE" .'
            }
        }
        stage('Load into kind') {
            steps {
                sh 'kind load docker-image "$APP_IMAGE" --name kind'
            }
        }
        stage('Deploy') {
            steps {
                sh '''
                    set -eu
                    kubectl set image --local -f k8s/deployment.yaml python-webapp="$APP_IMAGE" -o yaml > deployment.rendered.yaml
                    kubectl --context kind-kind -n default apply -f deployment.rendered.yaml
                    kubectl --context kind-kind -n default apply -f k8s/service.yaml
                    kubectl --context kind-kind -n default rollout status deployment/python-webapp --timeout=120s
                '''
            }
        }
    }
}
