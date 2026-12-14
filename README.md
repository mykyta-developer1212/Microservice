Microservice Demo: Python + Docker + Terraform + Kubernetes + CI/CD

A project demonstrating the cycle of a modern microservice: from writing an API in Python and autotests to deploying infrastructure as code (IaC) in a Kubernetes cluster and setting up a continuous delivery pipeline.

Architecture and technology stack

Python 3.12 + FastAPI: Web service with REST API and built-in interactive documentation (Swagger UI).
• Pytest: Modular testing of endpoints before assembly.
• Docker: Application packaging in a lightweight image based on python:3.12-slim.
• Terraform: Declarative infrastructure management in a cluster (creation of an isolated Namespace).
• Kubernetes: Container orchestration — launching 2 application replicas (Deployment), checking viability (readinessProbe) and balancing traffic (Service).
• GitHub Actions: Automatic CI/CD pipeline (testing → build image → publish to GitHub Container Registry → deploy to cluster).

Prerequisites (for Windows)

To run locally on the computer, the following must be installed:
1. Python 3.10+
2. Docker Desktop with Kubernetes enabled in Kubeadm mode (Settings → Kubernetes → Enable Kubernetes → Kubeadm).
3. Terraform 1.6+ (winget install Hashicorp.Terraform).
4. Git Bash.

Step-by-step project launch locally

1. Preparation of the environment and launch of tests

Activate the Python virtual environment, install the libraries, and check the functionality of the code:
bash
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
pytest
Expected result: 1 passed.

2. Building a local Docker image

Build the application image with the tag py-demo:local
bash
docker build -t py-demo:local .

3. Creation of infrastructure through Terraform

Initialize Terraform and create the py-demo namespace in the Kubernetes cluster:
bash
terraform -chdir=terraform init
terraform -chdir=terraform apply -auto-approve

4. Application deployment in Kubernetes

Expand pods and internal service, then wait for them to start:
bash
kubectl apply -f k8s/deployment.yaml
kubectl get pods -n py-demo
Make sure both pods are in 1/1 Running status.

5. Access to the application in the browser

Drop local port 8080 to service port 80 in Kubernetes:
bash
kubectl port-forward -n py-demo svc/py-demo 8080:80
