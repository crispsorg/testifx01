# testifx01



## Quick Start

### Prerequisites

- [Python 3.12](https://www.python.org/downloads/)
- pip

### Setup

```bash
git clone 
cd testifx01
pip install -r requirements.txt
```

### Run

```bash
uvicorn app.main:app --reload
```

The application will be available at `http://localhost:8080`.

### Test

```bash
pytest
```

## Project Structure

```
testifx01/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── routes/
│   └── models/
├── tests/
├── docs/
├── requirements.txt
├── Dockerfile
└── README.md
```

## Architecture

This project uses **FastApi** as the web framework. Containerized with Docker for consistent deployments.

## CI/CD

**GitHub Actions** workflow at `.github/workflows/ci.yml`.

Pipeline stages: lint → test → build → SBOM → Docker build

The pipeline runs on every push to `main` and on pull requests.

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/healthz` | GET | Liveness probe |
| `/ready` | GET | Readiness probe |
| `/api/...` | * | Application endpoints |

API documentation is available at `http://localhost:8080/swagger` (if configured).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for development guidelines.

## Security

See [SECURITY.md](SECURITY.md) for vulnerability reporting.

## License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.

---

*This project was scaffolded by [DPB](https://github.com/strali/dpb).*