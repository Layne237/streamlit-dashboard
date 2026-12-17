# Major Software Dashboard

A single-page Streamlit dashboard that displays information about major software products. The app is containerized with Docker and includes a Kubernetes deployment manifest.

## Docker Hub Image

- **Repository:** [`4techcameroun/hca2026`](https://hub.docker.com/r/4techcameroun/hca2026)
- **Tag:** `SMV1` (Song Martin, version 1)
- **Pull:** 

```bash
docker pull 4techcameroun/hca2026:SMV1
```

## Project Contents

- `app.py` — Streamlit dashboard application
- `requirements.txt` — Python dependencies (`streamlit`, `pandas`)
- `Dockerfile` — Container build definition (Python 3.9-slim, exposes port 8501)
- `.dockerignore` — Docker build context exclusions
- `k8s-dashboard.yaml` — Kubernetes Deployment (2 replicas) and NodePort Service
- `build_and_push.sh` — Script to build and push the Docker image (default tag: `SMV1`)

## Run Locally (Python)

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Run with Docker

```bash
docker build -t streamlit-dashboard .
docker run --rm -p 8080:8501 streamlit-dashboard
```

Or run the published image:

```bash
docker pull 4techcameroun/hca2026:SMV1
docker run --rm -p 8080:8501 4techcameroun/hca2026:SMV1
```

Then open `http://localhost:8080`.

## Kubernetes

```bash
kubectl apply -f k8s-dashboard.yaml
kubectl port-forward service/streamlit-dashboard-service 8080:80
```

Then open `http://localhost:8080` (or the local port you choose).

## Build & Push Script

```bash
chmod +x build_and_push.sh
./build_and_push.sh
```

The script uses `DOCKER_USER_PATH` and `VERSION_TAG` environment variables (defaults: `4techcameroun/hca2026`, `SMV1`).
