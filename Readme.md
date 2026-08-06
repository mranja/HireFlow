# HireFlow Analytics

HireFlow Analytics is a recruitment analytics platform designed to centralize candidate, interview, and department data into a single dashboard. The platform enables recruiters, HR managers, and administrators to monitor recruitment performance, analyze hiring metrics, identify pipeline bottlenecks, and generate detailed reports for data-driven decision-making.

## Overview

Recruitment data is often scattered across multiple systems, making it difficult for organizations to answer critical hiring questions. HireFlow Analytics addresses these challenges by providing a centralized recruitment management and analytics platform built entirely in Python using Streamlit and SQLite.

## Documentation

- [Architecture Diagram & Component Breakdown](docs/ARCHITECTURE.md)
- [CI/CD Workflow & Deployment](docs/CI_CD_WORKFLOW.md)

## Key Features

- **Analytics Dashboard**: View aggregate KPI metrics, offer acceptance rates, department breakdowns, and interactive funnel visualizations.
- **Candidate Pipeline Management**: Track and update candidate stages from Applied to Joined. 
- **Interview Tracking**: Record interview feedback, strengths/weaknesses, and interviewer ratings to identify top talent and top interviewers.
- **Reporting**: Export raw data and high-level reports to CSV, Excel, or PDF.
- **Performant Data Engine**: Leverages Pandas and Streamlit caching to process thousands of records efficiently, backed by SQLite.

## Technology Stack

- **Frontend & App Framework**: Streamlit (Python)
- **Data Processing**: Pandas, NumPy
- **Database**: SQLite (built-in)
- **Visualizations**: Plotly
- **CI/CD**: GitHub Actions (Pytest, Ruff)

## Getting Started

### 1. Clone Repository
```bash
git clone https://github.com/mranja/HireFlow.git
cd HireFlow
```

### 2. Setup Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
pip install -r requirements-dev.txt # Optional, for testing/linting
```

### 3. Configure
Copy the environment variables template:
```bash
cp .env.example .env
```

### 4. Run the Application
```bash
streamlit run app.py
```
Open `http://localhost:8501` in your browser.

## Testing & Linting
Ensure code quality by running the included GitHub Actions pipeline locally:
```bash
pytest tests/
ruff check .
ruff format --check .
```
