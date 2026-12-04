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

## Jenkins: deploy changes on main

1. Push this repository, including the [Jenkinsfile](./Jenkinsfile), to GitHub.
2. Use a trusted Jenkins agent on the kind host. Install Python 3, Git, Docker CLI, kind
   and kubectl there. In **Manage Jenkins > Nodes**, assign that agent the
   label `kind-local`. As the agent OS user, verify `docker info`,
   `kind get clusters` (must list `kind`) and
   `kubectl --context kind-kind -n default get deployment python-webapp`.
   The agent needs access to the Docker daemon used by kind. Configure the
   Jenkins Secret file credential `kind-kubeconfig` with context `kind-kind`,
   permitting deployment and service updates and rollout observation in `default`.
   Do not commit credentials or run untrusted pull request code on this agent.
3. With the Git and Pipeline plugins installed, create a **Pipeline** job.
   Choose **Pipeline script from SCM > Git**, enter the repository URL, set
   branch `*/main`, and leave the script path as `Jenkinsfile`. Select a
   read-only Jenkins credential if the repository is private.
4. Save and click **Build Now** once. Jenkins then polls GitHub every two
   minutes; a new commit on `main` triggers a build without a webhook.
5. To demonstrate automation, change the greeting in `index.html`, commit it
   and push to `main`. Without clicking Build Now again, check the new build's
   **Console Output** and run `kubectl get deployment python-webapp -o wide`.
   The `jenkins-<number>` image tag should match the Jenkins build number.
   Use the Service port-forward above to check the new greeting.

GitHub stores the source, not the built image. Jenkins builds the image on the
agent and loads it directly into kind; this workflow needs no image registry.
