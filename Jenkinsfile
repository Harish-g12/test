pipeline {
    agent { label 'kind-local' }

    triggers { pollSCM('H/2 * * * *') }

    options {
        disableConcurrentBuilds()
        timeout(time: 15, unit: 'MINUTES')
    }

    stages {
        stage('Test') {
            steps {
                sh 'python3 -m unittest -v'
            }
        }
        stage('Build image') {
            steps {
                script {
                    env.APP_IMAGE = "python-webapp:jenkins-${env.BUILD_NUMBER}"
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
                withCredentials([file(credentialsId: 'kind-kubeconfig', variable: 'KUBECONFIG')]) {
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
}
