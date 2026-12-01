# Experiment Report — Dockerizing FastAPI, CI/CD, Monitoring and Scaling

## Aim
To containerize a FastAPI Student API, build and publish a Docker image, automate testing and image publishing using GitHub Actions, and demonstrate monitoring, horizontal scaling, and load balancing.

## Objectives
- Create a FastAPI application with root, health, and students endpoints.
- Containerize the application using Docker.
- Run route tests through `automationTesting.py`.
- Automate tests, image build, and Docker Hub push using GitHub Actions.
- Add request logs and a health endpoint.
- Run two API instances and route traffic through Nginx using Docker Compose.

## Software / Requirements
- Python 3.12+
- VS Code or another code editor
- Docker Desktop
- Git and GitHub account
- Docker Hub account

## Project Files
- `main.py`: FastAPI app, sample student data, request logging middleware and routes.
- `Dockerfile`: builds the app container image.
- `automationTesting.py`: tests the API routes.
- `docker-compose.yml`: starts two API instances and Nginx.
- `nginx.conf`: configures Nginx as a reverse proxy/load balancer.
- `.github/workflows/ActionsYaml.yaml`: tests and Docker image build/push workflow.
- `requirements.txt`: Python dependencies.
- `.gitignore` and `.dockerignore`: prevent unwanted files/secrets from being committed or copied.

## Implementation Steps
1. Create a GitHub repository and add this project structure.
2. Create and commit `.gitignore` before adding any secrets or local `.env` file.
3. Install dependencies locally using `pip install -r requirements.txt`.
4. Start the app with `uvicorn main:app --reload`.
5. Visit `/`, `/health`, and `/students` to check responses.
6. Run `python automationTesting.py` to execute the route tests.
7. Build the Docker image with `docker build -t YOUR_DOCKER_USERNAME/fastapi-app:v0.1 .`.
8. Run the container and verify the health and students routes.
9. Create Docker Hub access token; add `DOCKERUSERNAME` and `DOCKERTOKEN` as GitHub Actions secrets.
10. Push to `main` to trigger the workflow. The workflow tests first, then builds the image and pushes on main-branch pushes.
11. Run `docker compose up --build -d` to launch two API instances behind Nginx.
12. Verify the load-balanced service through port 8080. View logs with `docker compose logs -f`.

## Commands
### Local
```bash
pip install -r requirements.txt
uvicorn main:app --reload
python automationTesting.py
```

### Docker image
```bash
docker build -t YOUR_DOCKER_USERNAME/fastapi-app:v0.1 .
docker run --rm -p 8000:8000 YOUR_DOCKER_USERNAME/fastapi-app:v0.1
```

### Docker Compose
```bash
docker compose up --build -d
docker compose ps
docker compose logs -f
docker compose down
```

## Expected Results
- `/` returns API name, framework, and running status.
- `/health` returns `{"status":"healthy"}`.
- `/students` returns the two sample student records.
- Tests pass for all three routes.
- Docker container starts and serves the API.
- GitHub Actions reports successful tests and build; on main pushes, Docker Hub push succeeds when secrets are configured.
- Nginx forwards requests to the API instances using the upstream configuration.

## Conclusion
The FastAPI application was packaged into a Docker image and the testing/build/push workflow was automated with GitHub Actions. Request logs and health checks provide basic observability, while Docker Compose runs multiple API instances behind Nginx to demonstrate horizontal scaling and load balancing.
