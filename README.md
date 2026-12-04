# Python HTTP server on Kubernetes

The Python entry point [app.py](./app.py) serves [index.html](./index.html)
on port 8000 using only the standard library.

From this directory, build and run with Docker:

```sh
docker build -t python-webapp:1 .
docker run --rm -p 127.0.0.1:8000:8000 python-webapp:1
```

In another terminal, run `curl -i http://127.0.0.1:8000/`.

If `kind get clusters` does not list `kind`, create it with
`kind create cluster --name kind`. Deploy the image to its default namespace:

```sh
kubectl config use-context kind-kind
kind load docker-image python-webapp:1 --name kind
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl set image deployment/python-webapp python-webapp=python-webapp:1
kubectl rollout status deployment/python-webapp
kubectl get deployments,pods
kubectl get service python-webapp-svc
```

The Service is internal to the cluster. Forward a local port:

```sh
kubectl port-forward service/python-webapp-svc 8080:80
```

Open http://localhost:8080 or run `curl -fsS http://localhost:8080/` from
another terminal. The page should say `Hello from Python!`. Press Ctrl+C to
stop forwarding; the deployment will keep running.

To remove this Deployment and Service:

```sh
kubectl --context kind-kind delete -f k8s/
```
