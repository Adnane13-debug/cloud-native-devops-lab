# Cloud-Native DevOps Lab

[![CI/CD Pipeline](https://github.com/Adnane13-debug/cloud-native-devops-lab/actions/workflows/cicd.yaml/badge.svg?branch=main)](https://github.com/Adnane13-debug/cloud-native-devops-lab/actions)

## Overview

A hands-on academic DevOps project demonstrating the
containerization, orchestration, automation and deployment
of cloud-native applications.

The project includes two Python Flask applications,
a Redis-backed visit counter, Kubernetes infrastructure,
reusable Helm charts and an automated CI/CD pipeline.

## Technologies

- Python and Flask
- Redis
- Docker and Docker Compose
- Kubernetes and kind
- Nginx Ingress
- Helm
- Git and GitHub
- GitHub Actions
- GitHub Container Registry (GHCR)
- Pytest
- Linux and VirtualBox
- TLS and HTTPS

## Application Architecture

```mermaid
flowchart TD
    A[Client] --> B[Nginx Ingress]
    B --> C[Flask Service]
    B --> D[Counter Service]
    C --> E[Flask Pods]
    D --> F[Counter Pods]
    F --> G[Redis StatefulSet]
    G --> H[Persistent Volume]
    I[Metrics Server] --> J[HPA]
    J --> E
```

## CI/CD Pipeline

```mermaid
flowchart TD
    A[Git Push or Pull Request] --> B[Pytest]
    A --> C[Helm Lint]
    B --> D[Docker Build]
    C --> D
    D --> E[GHCR - Main Branch]
    E --> F[Temporary Kubernetes Cluster]
    F --> G[Helm Deployment]
    G --> H[HTTP Smoke Test]
```

The pipeline automatically validates Python code and
Helm templates before building the Docker image.

On the main branch, the image is published to GHCR
using the Git commit SHA as its tag.

The application is then deployed into a temporary
kind cluster and validated through an HTTP smoke test.

Pull requests run validation and image building
without publishing or deploying the application.

## Repository Structure

```text
cloud-native-devops-lab/
├── .github/workflows/
├── flask-app/
├── compteur/
├── kubernetes/
├── flask-chart/
├── compteur-chart/
├── values-dev.yaml
├── values-prod.yaml
├── .gitignore
└── README.md
```

## Features

- Containerized Flask applications
- Multi-container application using Redis
- Kubernetes Deployments and Services
- Path-based and host-based Ingress routing
- HTTPS with a self-signed TLS certificate
- CPU and memory resource management
- Readiness and liveness probes
- Horizontal Pod Autoscaling
- StatefulSets and persistent storage
- Reusable Helm charts
- Isolated development and production-like environments
- Automated testing and CI/CD
- Git branching and pull request workflows

## Development and Production Environments

| Configuration | Development | Production-like |
|---|---|---|
| Namespace | tp6-dev | tp6-prod |
| Application replicas | 1 | 3-6 |
| Redis storage | 1 GiB | 2 GiB |
| Ingress | Enabled | Enabled |
| HPA | Disabled | Enabled |

Both environments use the same Helm chart with
different configuration files and independent Redis data.

## Getting Started

### Clone the repository

```bash
git clone https://github.com/Adnane13-debug/cloud-native-devops-lab.git
cd cloud-native-devops-lab
```

### Run the counter with Docker Compose

```bash
cd compteur
docker compose up -d --build
curl http://localhost:5000
```

### Run automated Python tests

From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r flask-app/requirements.txt pytest
cd flask-app
python -m pytest -v
```

### Kubernetes deployment

Requires Docker, kind, kubectl and Helm.

From the repository root:

```bash
kind create cluster --name tp6 --config kubernetes/kind-config.yaml

docker build -t flask-app:2.0 -t flask-app:4.0 flask-app
docker build -t compteur:1.0 compteur

kind load docker-image flask-app:2.0 flask-app:4.0 compteur:1.0 --name tp6

kubectl apply -f kubernetes/apps.yaml
kubectl get pods,svc
```

Ingress routing requires an installed Ingress controller.
CPU-based autoscaling also requires Metrics Server.

### Helm environments

After configuring the cluster and required controllers:

```bash
helm lint compteur-chart -f values-dev.yaml
helm lint compteur-chart -f values-prod.yaml

helm install compteur-dev compteur-chart \
  -n tp6-dev --create-namespace -f values-dev.yaml

helm install compteur-prod compteur-chart \
  -n tp6-prod --create-namespace -f values-prod.yaml
```

## Experimental Results

The following results were obtained during practical
experiments on a local Kubernetes cluster.

| Experiment | Observed result |
|---|---|
| Automated Python tests | 3 tests passed |
| Initial CI/CD pipeline | Successful in 1m 51s |
| Improved CI/CD pipeline | Successful in 1m 39s |
| Horizontal Pod Autoscaling | Scaled from 2 to 6 replicas, then back to 2 |
| Redis persistence | Counter continued after Pod deletion |
| StatefulSet scaling | Independent Redis instances and retained PVCs |
| Helm rollback | Previous deployment configuration restored |
| Dev/Prod isolation | Independent visit counters |
| Invalid Python response | Pipeline failure detected |
| Invalid Helm template | Pipeline failure detected |
| HTTPS | Successful encrypted HTTP request |

## Troubleshooting

During this project, several practical challenges were
encountered and investigated:

- Limited virtual machine memory
- Slow container image downloads
- Kubernetes rollout timeouts
- Ingress controller node placement
- Container image import errors
- Kubernetes DNS resolution
- Failed health checks
- Missing Python virtual environment dependencies
- Invalid Helm templates

A two-node kind cluster and swap memory were used to
adapt the laboratory to limited hardware resources.

## Skills Demonstrated

- Containerization and application deployment
- Container orchestration
- Kubernetes networking and service discovery
- Infrastructure configuration with YAML
- Persistent storage management
- Infrastructure packaging with Helm
- CI/CD automation
- Software testing and validation
- Git version control and collaboration
- Infrastructure troubleshooting

## Project Scope

This is an educational cloud-native laboratory developed
as part of a Bachelor's degree in Computer Engineering
and Artificial Intelligence.

The CI/CD pipeline validates and deploys the Flask application
in a temporary Kubernetes cluster. Redis and the separate
Helm environments were tested in the local laboratory.

The production-like environment is a simulation,
not a live production service.

The self-signed certificates, local kind configuration
and historical Ingress controller are intended for
laboratory use, not production infrastructure.

## Future Improvements

- Infrastructure as Code with Terraform
- GitOps with Argo CD
- Monitoring with Prometheus and Grafana
- Container security scanning
- Deployment to a managed Kubernetes cluster
- MLOps integration

