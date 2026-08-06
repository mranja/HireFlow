# API & Function Documentation

HireFlow Analytics uses a layered architecture. Rather than HTTP REST endpoints (as in the legacy architecture), data is accessed via internal Python module APIs.

## 1. Database Access Layer

These modules handle direct I/O with the underlying storage (SQLite / CSV).

### `backend/database/database.py` (Candidates)
- `init_db()`: Initializes the SQLite database and creates the `candidates` table if it does not exist.
- `insert_candidate(candidate: dict) -> int`: Inserts a new candidate into SQLite. **Validates** that required fields are present. Returns the row ID.
- `update_candidate(candidate_id: str, updates: dict)`: Updates dynamic fields for an existing candidate.
- `delete_candidate(candidate_id: str)`: Removes a candidate from the SQLite database.
- `update_candidate_stage(candidate_id: str, new_stage: str)`: Moves a candidate to a new pipeline stage.
- `mark_candidate_dropped(candidate_id: str, drop_off_reason: str)`: Marks a candidate as rejected/dropped and logs the reason.

### `backend/database/interviews_db.py` (Interviews)
- `init_interviews_db()`: Initializes the SQLite database and creates the `interviews` table.
- `insert_interview(interview: dict) -> int`: Stores a new interview record.
- `update_interview(interview_id: str, updates: dict)`: Modifies an existing interview record (e.g., updating ratings or feedback).
- `delete_interview(interview_id: str)`: Removes an interview record.

## 2. Business Logic & Utilities

These modules provide data to the Streamlit UI, handling caching, filtering, and normalization.

### `utils/candidates.py` & `backend/utils/candidates.py`
- `load_candidates() -> pd.DataFrame`: Fetches the entire candidate dataset. Cached via `@st.cache_data`.
- `search_candidates(df: pd.DataFrame, search_term: str) -> pd.DataFrame`: Performs a text search across multiple candidate fields (Name, Email, Position).
- `filter_candidates(df: pd.DataFrame, department: str, stage: str, position: str) -> pd.DataFrame`: Filters the candidate pool based on exact matches for dashboard dropdowns.

### `utils/interviews.py` & `backend/utils/interviews.py`
- `load_interviews() -> pd.DataFrame`: Fetches the interview dataset. Cached via `@st.cache_data`.
- `get_interviews_for_candidate(df: pd.DataFrame, candidate_id: str) -> pd.DataFrame`: Extracts all interview rounds tied to a specific candidate ID.

### `utils/analytics.py`
Core analytics engine. All primary functions are wrapped in `@st.cache_data(ttl=60)` for performance.
- `department_breakdown(df, ...)`: Aggregates total candidate counts or summed values grouped by Department.
- `outcome_distribution(df, ...)`: Returns the distribution of candidate statuses (e.g., Active vs Rejected).
- `trend_over_time(df, freq='M', ...)`: Groups applications by date periods (Daily, Weekly, Monthly) for time-series charts.
- `interviewer_performance(df, ...)`: Calculates average ratings and selection rates per interviewer.
- `summarize_recruitment_metrics(df, ...)`: A macro-function that runs the core dashboard aggregations in a single pass.

### `utils/exporters.py`
- `dataframe_export_bundle(df: pd.DataFrame, basename: str, ...)`: Returns a dictionary of bytes objects representing the provided DataFrame in CSV, Excel (xlsx), and PDF formats. Gracefully falls back if external libraries (`openpyxl`, `reportlab`) are unavailable.
