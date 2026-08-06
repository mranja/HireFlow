# HireFlow Analytics - Architecture

This document outlines the software architecture for HireFlow Analytics.

## High-Level Architecture Diagram

```mermaid
flowchart TD
    User([User / Browser])
    
    subPages[Pages & Routing]
    subUI[UI Components]
    
    subUtils[Business Logic & Utils]
    subDatabase[Database Layer]
    
    subStorage[(SQLite DB)]
    subCSV[(CSV Data - Legacy)]

    User -->|Interacts| subPages
    subPages -->|Renders| subUI
    subPages -->|Calls| subUtils
    
    subUtils -->|Reads/Writes| subDatabase
    subUtils -->|Analyzes| subUtils
    
    subDatabase -->|SQL Queries| subStorage
    subDatabase -.->|Fallback/Legacy| subCSV

    %% Grouping
    subgraph Streamlit Frontend
        subPages
        subUI
    end
    
    subgraph Backend Core
        subUtils
        subDatabase
    end
    
    subgraph Storage
        subStorage
        subCSV
    end
```

## Component Breakdown

1. **Frontend (Streamlit)**:
   - **`app.py`**: The main entry point. Handles routing and environment initialization.
   - **`pages/`**: Contains the individual Streamlit pages (Dashboard, Candidates, Interviews, Departments, Analytics, Reports).
   - **`components/`**: Reusable UI elements (`ui.py` for design system, `sidebar.py`, `state.py` for session management).

2. **Backend / Business Logic**:
   - **`utils/analytics.py`**: Core pandas-based aggregation engine for metrics and dashboard charts. Heavily leverages `@st.cache_data`.
   - **`utils/candidates.py` & `utils/interviews.py`**: High-level data access and filtering logic.
   - **`utils/search.py`**: Shared search and filter utilities.
   - **`utils/exporters.py`**: Data export handlers (CSV, PDF, Excel).

3. **Database Layer**:
   - **`backend/database/database.py`**: SQLite database interactions for Candidates.
   - **`backend/database/interviews_db.py`**: SQLite interactions for Interviews.
   - **`backend/utils/`**: Wrapper functions connecting the SQLite/CSV implementations to the UI.

4. **Storage**:
   - **SQLite**: Primary persistent data store.
   - **CSV**: Legacy storage / fallback mechanism for early implementations.

## Design Decisions
- **Streamlit Caching**: Expensive pandas aggregations in `utils/analytics.py` and data fetching are cached via `@st.cache_data` with time-to-live (TTL) to balance performance and freshness.
- **SQLite Indexing**: Indexes have been applied to frequently queried columns (e.g., Status, Department, Position) to prevent full table scans.
- **Defensive Programming**: Strict input validation and edge-case handling are implemented at the `database` and `utils` layer to ensure UI actions cannot crash the backend.
