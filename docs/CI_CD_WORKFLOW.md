# Continuous Integration and Continuous Deployment (CI/CD)

HireFlow Analytics leverages GitHub Actions to automate code quality checks, testing, and deployment processes.

## Workflow Diagram

```mermaid
flowchart LR
    Push[Developer Push/PR] --> CI
    
    subgraph GitHub Actions - CI
        Lint[Ruff Lint & Format]
        Test[Pytest Suite]
        Lint --> Test
    end
    
    CI -->|Success| CD
    
    subgraph GitHub Actions - CD
        Deploy[Trigger Deploy]
    end
    
    Deploy --> Hosting[PaaS / Streamlit Cloud]
```

## 1. Continuous Integration (CI)

The CI pipeline (`.github/workflows/ci.yml`) runs on every Pull Request to `main` and every direct push to `main`. It ensures all code meets formatting standards and passes all functional tests.

### Jobs
- **Linting (`ruff`)**: Checks code style against Pycodestyle, Pyflakes, Isort, and Bugbear rules. It also validates code formatting.
- **Testing (`pytest`)**: Installs all dependencies from `requirements.txt` and executes the unit tests located in the `tests/` directory.

## 2. Continuous Deployment (CD)

The CD pipeline (`.github/workflows/cd.yml`) triggers on a push to `main` after a successful merge.

### Configuration
- **Environment Management**: The application loads configuration from environment variables (via `python-dotenv`). A template is provided in `.env.example`.
- **PaaS Readiness**: 
  - `Procfile`: Configured to launch the Streamlit app (`web: streamlit run app.py --server.port $PORT --server.address 0.0.0.0`).
  - `runtime.txt`: Enforces `python-3.12.*` for buildpacks (e.g., Heroku, Render).
- **Streamlit Community Cloud**: Automatically detects the repository and updates on pushes to `main`.
