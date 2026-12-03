DevOps Price Calculator

A small Flask API for calculating ride-style distance-based pricing, built as an end-to-end DevOps portfolio project: containerized, tested and deployed through a real CI/CD pipeline onto Kubernetes, behind an NGINX reverse proxy with rate limiting.

The point of this project isn't the API itself — it's everything around it: the pipeline that tests and ships it, the container it runs in, and the Kubernetes manifests that keep it healthy in production.

Architecture
                         ┌─────────────────────────┐
  GitHub push/PR  ───▶   │   GitHub Actions CI      │
                         │  checkout → unit tests    │
                         │  → docker build → smoke   │
                         │  test → push to Docker Hub│
                         └─────────────┬────────────┘
                                       │ image: tariqgit1/price-calculator:v1
                                       ▼
                         ┌─────────────────────────┐
     Client request ───▶ │   NGINX (reverse proxy)  │
                         │   rate limit: 10 req/s    │
                         │   on /calculate (429 if   │
                         │   exceeded)               │
                         └─────────────┬────────────┘
                                       ▼
                         ┌─────────────────────────┐
                         │  price-app Deployment     │
                         │  3 replicas                │
                         │  readiness + liveness      │
                         │  probes on /health         │
                         │  CPU/memory requests+limits│
                         └─────────────────────────┘
API
Endpoint	Method	Description
/	GET	Basic status message
/health	GET	Health check, used by Kubernetes readiness/liveness probes
/calculate?distance={km}	GET	Returns {distance_km, total_price, currency} for a given distance (base fare + per-km rate); rejects invalid/out-of-range distances with 400
Tech stack
App: Python 3.13, Flask
Container: Docker (slim Python base image)
Reverse proxy: NGINX — reverse proxy + per-route rate limiting (limit_req_zone, 10 requests/sec on /calculate, returns 429 over the limit)
CI/CD: GitHub Actions — runs unit tests, builds the Docker image, smoke-tests the container with a health-check curl, then tags and pushes to Docker Hub (:v1 and the commit SHA) only on pushes to main
Orchestration: Kubernetes — 3-replica Deployment, readiness and liveness probes on /health, CPU/memory requests and limits, a separate NGINX Deployment + ConfigMap + Service in front of it
Running locally
# with Docker
docker build -t price-calculator .
docker run -p 5000:5000 price-calculator
curl http://localhost:5000/calculate?distance=10

# or directly
pip install -r requirements.txt
python app.py
Running the tests
pip install -r requirements.txt
python -m unittest -v
5 unit tests cover the home and health endpoints, correct pricing for two distances, and rejection of an invalid (negative) distance.

CI/CD pipeline
Defined in .github/workflows/ci.yml. On every push/PR to main:

Checkout + set up Python 3.13
Install dependencies, run the unit test suite
Build the Docker image
Run the built image as a container and smoke-test it with a retried curl against /health
On main only (not PRs): log in to Docker Hub and push the image tagged with both the commit SHA and v1
Always: print container logs and clean up the test container
Deploying to Kubernetes
Manifests live in k8s/:

deployment.yaml — the API itself: 3 replicas, resource requests/limits, readiness + liveness probes
service.yaml — internal Service exposing the API to NGINX
nginx-deployment.yaml / nginx-configmap.yaml / nginx-service.yaml — the NGINX reverse proxy, its config (rate limiting), and its Service
kubectl apply -f k8s/
Project structure
.
├── .github/workflows/ci.yml   # CI/CD pipeline
├── k8s/                       # Kubernetes manifests
│   ├── deployment.yaml
│   ├── service.yaml
│   ├── nginx-deployment.yaml
│   ├── nginx-configmap.yaml
│   └── nginx-service.yaml
├── app.py                     # Flask API
├── test_app.py                # Unit tests
├── Dockerfile
├── nginx.conf
└── requirements.txt
Author
Mohammed Tariq — LinkedIn
