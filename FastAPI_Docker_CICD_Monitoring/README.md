# FastAPI Docker CI/CD Monitoring and Scaling

This project demonstrates a small FastAPI Student API with Docker, GitHub Actions, Docker Hub, request logging, health checks, horizontal scaling, and Nginx load balancing.

## Routes
- `GET /` — basic API status
- `GET /health` — health check
- `GET /students` — list sample students

## Run locally
```bash
python -m venv venv
# Windows PowerShell:
.\venv\Scripts\Activate.ps1
# Install packages:
pip install -r requirements.txt
uvicorn main:app --reload
```
Open `http://localhost:8000/health`.

## Test
```bash
python automationTesting.py
```

## Docker build and run
```bash
docker build -t YOUR_DOCKER_USERNAME/fastapi-app:v0.1 .
docker run --rm -p 8000:8000 YOUR_DOCKER_USERNAME/fastapi-app:v0.1
```

## Docker Compose (two API instances + Nginx)
```bash
docker compose up --build -d
```
Open `http://localhost:8080/health` and `http://localhost:8080/students`.

Stop services:
```bash
docker compose down
```

## GitHub Actions / Docker Hub
1. Create a Docker Hub access token.
2. In GitHub repo Settings → Secrets and variables → Actions, create:
   - `DOCKERUSERNAME` — your Docker Hub username
   - `DOCKERTOKEN` — Docker Hub access token
3. Push to `main`. The workflow runs tests, builds the image, and pushes it to Docker Hub.

**Never commit tokens or `.env` files.**
