"""Department Management page for HireFlow Analytics."""

from __future__ import annotations

from typing import Any

import pandas as pd
import streamlit as st

from backend.database.database import get_all_candidates
from components.charts import render_bar_chart
from components.filters import render_filter_context
from components.state import loading_scope, render_empty_state, render_error_state
from components.ui import apply_design_system

DEPARTMENT_COLUMNS = [
    "Department Name",
    "Department Head",
    "Recruiters",
    "Candidates",
    "Open Positions",
    "Status",
    "Created Date",
]

DEPARTMENT_STATUSES = [
    "Active",
    "Hiring",
    "Paused",
    "Inactive",
]

SORT_OPTIONS = [
    "Department Name",
    "Department Head",
    "Recruiters",
    "Candidates",
    "Open Positions",
    "Created Date",
]

ACTIVITY_EVENTS = [
    ("Department Created", "Date placeholder will appear after backend connection."),
    ("Recruiter Assigned", "Recruiter details will display once available."),
    ("Job Opened", "Open position entries will be populated later."),
    ("Candidate Assigned", "Candidate assignment updates will appear here."),
    ("Hiring Completed", "Completion status will render after backend integration."),
]


def _apply_page_style() -> None:
    """Apply consistent department management page styling."""
    st.markdown(
        """
        <style>
        .block-container {
            max-width: 1440px;
        }
        .hf-small-card {
            background: linear-gradient(135deg, var(--hf-surface) 0%, var(--hf-surface-container) 100%);
            border: 1px solid var(--hf-border);
            border-radius: 14px;
            padding: 1rem;
            min-height: 130px;
        }
        .hf-card-label {
            color: var(--hf-text-secondary);
            font-size: 12px;
            font-weight: 500;
            letter-spacing: 0.01em;
            margin-bottom: 0.35rem;
            text-transform: uppercase;
        }
        .hf-card-value {
            color: var(--hf-text-primary);
            font-size: 1rem;
            font-weight: 700;
            margin-bottom: 0.75rem;
        }
        .hf-card-note {
            color: var(--hf-text-secondary);
            font-size: 0.88rem;
            line-height: 1.5;
        }
        .hf-metric-grid {
            gap: 1rem;
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
        }
        .hf-chart-placeholder {
            min-height: 260px;
            padding: 1rem;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .hf-activity-item {
            border: 1px solid var(--hf-border);
            border-radius: 12px;
            background-color: var(--hf-surface);
            padding: 1rem;
            margin-bottom: 0.8rem;
        }
        .hf-activity-title {
            color: var(--hf-text-primary);
            font-size: 1rem;
            font-weight: 700;
            margin-bottom: 0.25rem;
        }
        .hf-activity-meta {
            color: var(--hf-text-secondary);
            font-size: 0.92rem;
            line-height: 1.5;
        }
        .hf-detail-label {
            color: var(--hf-text-secondary);
            font-size: 12px;
            font-weight: 500;
            letter-spacing: 0.01em;
            margin-bottom: 0.35rem;
            text-transform: uppercase;
        }
        .hf-detail-value {
            color: var(--hf-text-primary);
            font-size: 0.95rem;
            font-weight: 600;
            margin-bottom: 1rem;
        }
        .hf-details-grid {
            gap: 1rem;
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
        }
        .hf-disabled-button {
            opacity: 0.65;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )



def _render_header() -> None:
    """Render the department management page header and description."""
    st.markdown('<div class="hf-breadcrumb">Dashboard &gt; Departments</div>', unsafe_allow_html=True)
    st.markdown('<div class="hf-page-title">Department Management</div>', unsafe_allow_html=True)
    st.markdown(
        (
            '<div class="hf-page-subtitle">'
            'Review department performance, operational health, and hiring readiness. '
            'All data will populate automatically after backend integration.'
            '</div>'
        ),
        unsafe_allow_html=True,
    )


def _empty_department_dataframe() -> pd.DataFrame:
    """Return an empty dataframe with the expected department schema."""
    return pd.DataFrame(columns=DEPARTMENT_COLUMNS)


def _render_summary_metrics() -> None:
    """Render top KPI cards for departments."""
    cols = st.columns(5, gap="large")
    cols[0].metric("Total Departments", "—")
    cols[1].metric("Active Departments", "—")
    cols[2].metric("Total Recruiters", "—")
    cols[3].metric("Total Candidates", "—")
    cols[4].metric("Open Positions", "—")


def _render_toolbar() -> None:
    """Render search, status, sort, and refresh controls."""
    with st.container():
        search_col, status_col, sort_col, refresh_col = st.columns([1.6, 1.1, 1.1, 0.7], gap="large")

        with search_col:
            st.text_input(
                "Search Department",
                placeholder="Search by department name or department head",
                key="department_search",
            )

        with status_col:
            st.multiselect(
                "Status Filter",
                options=DEPARTMENT_STATUSES,
                placeholder="All statuses",
                key="department_status_filter",
            )

        with sort_col:
            st.selectbox(
                "Sort by",
                options=SORT_OPTIONS,
                index=0,
                key="department_sort",
            )

        with refresh_col:
            st.write("")
            st.button("Refresh", on_click=lambda: None, use_container_width=True)


def _render_department_table() -> None:
    """Render the department table layout with an enterprise empty state."""
    st.subheader("Department List")
    st.markdown(
        'Use the search, status filter, and sort controls to narrow your department list.',
    )

    department_df = _empty_department_dataframe()
    if department_df.empty:
        render_empty_state(
            "No department data available.",
            "Department records will appear here after backend integration.",
            icon="building",
        )
        st.dataframe(department_df, hide_index=True, use_container_width=True)
        return

    st.dataframe(department_df, hide_index=True, use_container_width=True)


def _render_department_details() -> None:
    """Render the left-hand department details panel."""
    st.subheader("Department Details")
    with st.expander("Department overview", expanded=True):
        with st.container():
            cols = st.columns([1.05, 1], gap="large")
            with cols[0]:
                st.markdown(
                    '<div class="hf-small-card">'
                    '<div class="hf-detail-label">Department Name</div>'
                    '<div class="hf-detail-value">No department selected</div>'
                    '<div class="hf-detail-label">Department Description</div>'
                    '<div class="hf-detail-value">Department information will appear after backend integration.</div>'
                    '<div class="hf-detail-label">Department Head</div>'
                    '<div class="hf-detail-value">—</div>'
                    '<div class="hf-detail-label">Team Size</div>'
                    '<div class="hf-detail-value">—</div>'
                    '</div>',
                    unsafe_allow_html=True,
                )
            with cols[1]:
                st.markdown(
                    '<div class="hf-small-card">'
                    '<div class="hf-detail-label">Number of Recruiters</div>'
                    '<div class="hf-detail-value">—</div>'
                    '<div class="hf-detail-label">Active Candidates</div>'
                    '<div class="hf-detail-value">—</div>'
                    '<div class="hf-detail-label">Open Positions</div>'
                    '<div class="hf-detail-value">—</div>'
                    '<div class="hf-detail-label">Hiring Status</div>'
                    '<div class="hf-detail-value">Awaiting data</div>'
                    '</div>',
                    unsafe_allow_html=True,
                )

        st.markdown(
            '<div class="hf-small-card" style="margin-top: 1rem;">'
            '<div class="hf-details-grid">'
            '<div><div class="hf-detail-label">Contact Email</div><div class="hf-detail-value">—</div></div>'
            '<div><div class="hf-detail-label">Contact Number</div><div class="hf-detail-value">—</div></div>'
            '<div><div class="hf-detail-label">Last Updated</div><div class="hf-detail-value">—</div></div>'
            '</div>'
            '</div>',
            unsafe_allow_html=True,
        )


def _render_statistics_section() -> None:
    """Render the department statistics section ready for Plotly charts."""
    st.subheader("Department Statistics")
    st.markdown(
        'These charts will display once department analytics data is connected to the backend.',
    )

    stat_cols = st.columns(2, gap="large")
    with stat_cols[0]:
        st.metric("Candidates per Department", "—")
        render_empty_state("No chart data yet.", "Candidates per department will render here.", icon="analytics", height=200)
    with stat_cols[1]:
        st.metric("Recruiters per Department", "—")
        render_empty_state("No chart data yet.", "Recruiters per department will render here.", icon="analytics", height=200)

    stat_cols = st.columns(2, gap="large")
    with stat_cols[0]:
        st.metric("Open Positions", "—")
        render_empty_state("No chart data yet.", "Open positions will render here.", icon="analytics", height=200)
    with stat_cols[1]:
        st.metric("Hiring Progress", "—")
        render_empty_state("No chart data yet.", "Hiring progress will render here.", icon="analytics", height=200)


def _render_activity_timeline() -> None:
    """Render the department activity timeline placeholders."""
    st.subheader("Department Activity Timeline")
    st.markdown(
        'This timeline will show department activity events after backend integration.',
    )

    with st.expander("Department activity timeline", expanded=True):
        for title, description in ACTIVITY_EVENTS:
            st.markdown(
                f"""
                <div class="hf-activity-item">
                    <div class="hf-activity-title">{title}</div>
                    <div class="hf-activity-meta">{description}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def _render_action_panel() -> None:
    """Render action buttons that are disabled until backend integration."""
    st.subheader("Action Panel")
    button_rows = [
        ["Add Department", "Edit Department", "Delete Department"],
        ["Assign Recruiter", "View Candidates", "View Analytics"],
    ]

    for row in button_rows:
        cols = st.columns(3, gap="large")
        for index, label in enumerate(row):
            cols[index].button(label, disabled=True, use_container_width=True)


def _department_summary(candidates: pd.DataFrame) -> pd.DataFrame:
    """Create a department-level view from the persisted candidate records."""
    if candidates.empty or "Department" not in candidates.columns:
        return _empty_department_dataframe()

    dept_ser = candidates["Department"].astype(str).str.strip()
    source = candidates.loc[dept_ser.ne("")].copy()
    if source.empty:
        return _empty_department_dataframe()

    for required_col in ["Recruiter", "Candidate ID", "Current Stage"]:
        if required_col not in source.columns:
            source[required_col] = "" if required_col != "Candidate ID" else source.index.astype(str)

    summary = source.groupby("Department", dropna=False).agg(
        **{
            "Department Head": ("Recruiter", lambda values: next((str(value) for value in values if str(value).strip()), "Unassigned")),
            "Recruiters": ("Recruiter", lambda values: values.replace("", pd.NA).nunique()),
            "Candidates": ("Candidate ID", "size"),
            "Open Positions": ("Current Stage", lambda values: int(values.isin(["Applied", "Screening", "Assessment"]).sum())),
        }
    ).reset_index().rename(columns={"Department": "Department Name"})
    summary["Status"] = summary["Open Positions"].map(lambda count: "Hiring" if count else "Active")
    summary["Created Date"] = "Candidate data"
    return summary[DEPARTMENT_COLUMNS]


def _render_live_department_workspace(candidates: pd.DataFrame) -> None:
    """Render the functional departments workspace using existing candidate data."""
    departments = _department_summary(candidates)
    metrics = st.columns(5)
    metrics[0].metric("Total Departments", len(departments))
    dept_status = departments["Status"] if "Status" in departments.columns else pd.Series(dtype=str)
    metrics[1].metric("Active Departments", int(dept_status.isin(["Active", "Hiring"]).sum()))
    recruiter_ser = candidates["Recruiter"] if "Recruiter" in candidates.columns else pd.Series(dtype=str)
    metrics[2].metric("Total Recruiters", recruiter_ser.replace("", pd.NA).nunique())
    metrics[3].metric("Total Candidates", len(candidates))
    open_pos = departments["Open Positions"].sum() if "Open Positions" in departments.columns else 0
    metrics[4].metric("Open Positions", int(open_pos) if not departments.empty else 0)

    search_col, status_col, sort_col = st.columns([1.6, 1, 1])
    with search_col:
        search = st.text_input("Search departments", placeholder="Search by department or department head")
    with status_col:
        statuses = st.multiselect("Status", DEPARTMENT_STATUSES)
    with sort_col:
        sort_by = st.selectbox("Sort by", SORT_OPTIONS)
    filtered = departments.copy()
    if search.strip() and not filtered.empty:
        searchable = [c for c in ["Department Name", "Department Head"] if c in filtered.columns]
        if searchable:
            match = filtered[searchable].astype(str).apply(
                lambda column: column.str.contains(search.strip(), case=False, regex=False)
            ).any(axis=1)
            filtered = filtered.loc[match]
    if statuses and "Status" in filtered.columns:
        filtered = filtered.loc[filtered["Status"].isin(statuses)]
    if sort_by in filtered.columns:
        filtered = filtered.sort_values(sort_by, kind="mergesort")

    st.markdown('<div class="hf-section-title">Department List</div>', unsafe_allow_html=True)
    if filtered.empty:
        render_empty_state("No departments match these filters.", "Try clearing the search or create candidates with department details.")
    else:
        st.dataframe(filtered, hide_index=True, use_container_width=True, height=min(420, 80 + len(filtered) * 38))

    if departments.empty or "Department Name" not in departments.columns:
        return
    selected_name = st.selectbox("Department details", departments["Department Name"].tolist())
    selected = departments.loc[departments["Department Name"] == selected_name].iloc[0]
    selected_candidates = candidates.loc[candidates["Department"] == selected_name] if "Department" in candidates.columns else pd.DataFrame()
    details_col, activity_col = st.columns([1.1, 1], gap="large")
    with details_col:
        with st.container(border=True):
            st.subheader(selected_name)
            st.caption("Department operational summary")
            values = st.columns(2)
            values[0].metric("Candidates", int(selected.get("Candidates", 0)))
            values[1].metric("Open pipeline", int(selected.get("Open Positions", 0)))
            st.write(f"**Department head:** {selected.get('Department Head', 'Unassigned')}")
            st.write(f"**Recruiters:** {selected.get('Recruiters', 0)}")
            st.write(f"**Status:** {selected.get('Status', 'Active')}")
    with activity_col:
        with st.container(border=True):
            st.subheader("Hiring mix")
            if selected_candidates.empty or "Current Stage" not in selected_candidates.columns:
                st.caption("No candidate data for this department.")
            else:
                stage_counts = selected_candidates.groupby("Current Stage").size().reset_index(name="Candidates")
                render_bar_chart(stage_counts, "Current Stage", "Candidates", height=250, title="Candidates by stage")

    st.markdown('<div class="hf-section-title">Department comparison</div>', unsafe_allow_html=True)
    if "Department Name" in departments.columns and "Candidates" in departments.columns:
        chart_data = departments[["Department Name", "Candidates"]].rename(columns={"Department Name": "Department"})
        render_bar_chart(chart_data, "Department", "Candidates", height=300, title="Candidate distribution")


def main() -> None:
    """Render the Department Management page."""
    _apply_page_style()
    apply_design_system()
    _render_header()
    render_filter_context()

    try:
        with loading_scope("Fetching recruitment data..."):
            candidates = get_all_candidates()
    except Exception:  # noqa: BLE001 - keep the page usable instead of crashing
        render_error_state(
            "Unable to load departments",
            "Something went wrong while preparing department metrics.",
        )
        return

    _render_live_department_workspace(candidates)


if __name__ == "__main__":
    st.set_page_config(
        page_title="Departments | HireFlow Analytics",
        layout="wide",
    )
    main()
