# Major Software Dashboard

A single-page Streamlit dashboard that displays information about major software products. The app is containerized with Docker and includes a Kubernetes deployment manifest.

## Docker Image (target)

- **Target Docker Hub repository:** [`4techcameroun/hca2026`](https://hub.docker.com/r/4techcameroun/hca2026)
- **Target tag:** `V1`
- **Status:** Built and tagged locally; **not yet pushed** to Docker Hub (pending registry credentials/access).

### Push (once access is granted)

```bash
docker login -u 4techcameroun
docker tag myregistry/data-apps:V1 4techcameroun/hca2026:V1
docker push 4techcameroun/hca2026:V1
```

Or use the provided script (builds and pushes `4techcameroun/hca2026:V1` by default):

```bash
chmod +x build_and_push.sh
./build_and_push.sh
```

## Project Contents

- `app.py` — Streamlit dashboard application
- `requirements.txt` — Python dependencies (`streamlit`, `pandas`)
- `Dockerfile` — Container build definition (Python 3.9-slim, exposes port 8501)
- `.dockerignore` — Docker build context exclusions
- `k8s-dashboard.yaml` — Kubernetes Deployment (2 replicas) and NodePort Service
- `build_and_push.sh` — Script to build and push the Docker image (default tag: `V1`)

## Run Locally (Python)

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Run with Docker (local image)

```bash
docker build -t streamlit-dashboard .
docker run --rm -p 8080:8501 streamlit-dashboard
```

Then open `http://localhost:8080`.

## Kubernetes

```bash
kubectl apply -f k8s-dashboard.yaml
kubectl port-forward service/streamlit-dashboard-service 8080:80
```

Then open `http://localhost:8080` (or the local port you choose).
