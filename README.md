# My DevOps Starter App

A minimal Python web application with full CI/CD pipeline via GitHub Actions.

## Quick Start

```bash
# Local development
make install
make test
make run

# Access the app
curl http://localhost:8080/health
```

## Project Structure

```
├── .github/workflows/
│   ├── ci.yml            # Lint → Test → Build
│   └── deploy.yml        # Build & Push to Docker Hub
├── src/
│   └── app.py            # Flask web application
├── tests/
│   └── test_app.py       # Unit tests
├── Dockerfile            # Multi-stage container build
├── docker-compose.yml    # Local development stack
├── Makefile              # Common commands
└── requirements.txt      # Python dependencies
```

## CI/CD Pipeline

### CI (`ci.yml`) — runs on every push/PR
1. **Lint** — flake8 code style check
2. **Test** — pytest with coverage report
3. **Build** — Docker image build + smoke test

### Deploy (`deploy.yml`) — runs on main branch
1. **Build & Push** — push image to Docker Hub with git SHA tag

## Required GitHub Secrets

Set these in `Settings → Secrets → Actions`:

| Secret            | Value                |
|-------------------|----------------------|
| `DOCKER_USERNAME` | Docker Hub username  |
| `DOCKER_TOKEN`    | Docker Hub access token |

## API Endpoints

| Method | Path            | Description      |
|--------|-----------------|------------------|
| GET    | `/health`       | Health check     |
| GET    | `/`             | Root message     |
| GET    | `/api/greet/:name` | Greeting     |
