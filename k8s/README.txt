Lab 6 Kubernetes manifests

Run from the project root (folder containing api-gateway/ and storage/).

1. minikube start --driver=docker
2. eval $(minikube docker-env)
3. docker build -t lab6-storage:latest ./storage
4. docker build -t lab6-api-gateway:latest ./api-gateway
5. kubectl apply -f k8s/namespace.yaml
6. kubectl apply -f k8s/secret.yaml
7. kubectl apply -f k8s/postgres.yaml
8. kubectl apply -f k8s/storage.yaml
9. kubectl apply -f k8s/api-gateway.yaml
10. kubectl -n lab6 get pods
11. kubectl -n lab6 rollout status deployment/postgres
12. kubectl -n lab6 rollout status deployment/storage
13. kubectl -n lab6 rollout status deployment/api-gateway
14. minikube service api-gateway -n lab6

secret.yaml uses the Compose defaults you provided. Replace them for real use.
