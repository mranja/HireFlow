"""Executive reporting workspace for HireFlow Analytics."""

from __future__ import annotations

from datetime import datetime

import pandas as pd
import streamlit as st

from backend.database.database import get_all_candidates
from backend.database.interviews_db import get_all_interviews
from components.charts import render_bar_chart, render_pie_chart
from components.filters import render_filter_context
from components.metrics import render_kpi_grid
from components.pagination import paginate_dataframe
from components.state import loading_scope, render_empty_state, render_error_state
from components.ui import apply_design_system, render_page_header
from backend.utils.analytics import department_breakdown
from backend.utils.exporters import dataframe_export_bundle, has_openpyxl, has_reportlab


def _report_sources() -> dict[str, pd.DataFrame]:
    """Load report data from the existing data access layer."""
    candidates = get_all_candidates()
    interviews = get_all_interviews()
    return {
        "Candidate Pipeline Report": candidates,
        "Interview Feedback Report": interviews,
        "Department Hiring Report": department_breakdown(candidates),
    }


def _render_report_filters(candidates: pd.DataFrame) -> bool:
    """Render interactive report filtering controls."""
    depts = ["All departments", *sorted(candidates["Department"].dropna().unique())] if not candidates.empty and "Department" in candidates.columns else ["All departments"]
    positions = ["All positions", *sorted(candidates["Position"].dropna().unique())] if not candidates.empty and "Position" in candidates.columns else ["All positions"]
    stages = ["All stages", *sorted(candidates["Current Stage"].dropna().unique())] if not candidates.empty and "Current Stage" in candidates.columns else ["All stages"]

    with st.container(border=True):
        st.markdown("#### Report filters")
        first_row = st.columns(4, gap="medium")
        first_row[0].selectbox("Department", depts, key="report_dept_filter")
        first_row[1].selectbox("Position", positions, key="report_pos_filter")
        first_row[2].selectbox("Recruitment stage", stages, key="report_stage_filter")
        first_row[3].selectbox("Interview outcome", ["All outcomes", "Selected", "Rejected", "Pending"], key="report_outcome_filter")
        second_row = st.columns([1, 1, 1, .7], gap="medium")
        second_row[0].date_input("Date range", value=None, key="report_date_filter")
        second_row[1].selectbox("Candidate status", ["All statuses", "Active", "Joined", "Rejected"], key="report_status_filter")
        with second_row[2]:
            st.write("")
            if st.button("Reset filters", use_container_width=True):
                st.rerun()
        with second_row[3]:
            st.write("")
            return st.button("Generate report", type="primary", use_container_width=True)


def _render_status() -> None:
    """Display report preparation metadata."""
    prepared_at = st.session_state.get("report_generated_at", datetime.now())
    state = "Generated"
    generated_time = prepared_at.strftime("%d %b %Y, %I:%M %p")
    status_cols = st.columns(4, gap="medium")
    status_cols[0].metric("Report status", state)
    status_cols[1].metric("Generated time", generated_time)
    status_cols[2].metric("Prepared by", "Current user")
    status_cols[3].metric("Report version", "Draft 1.0")
    st.caption("Applied filters: global workspace selections are shown above; report-specific filters await backend integration.")


def _render_preview(sources: dict[str, pd.DataFrame]) -> None:
    """Render an executive report preview from available application data."""
    candidates = sources["Candidate Pipeline Report"]
    interviews = sources["Interview Feedback Report"]
    departments = sources["Department Hiring Report"]
    st.markdown("#### Executive report preview")
    render_kpi_grid(
        [
            {"title": "Candidates", "value": len(candidates), "icon": "candidates", "subtitle": "Candidate records in the current source.", "trend_placeholder": "Live source", "status_color": "#315cf3"},
            {"title": "Interviews", "value": len(interviews), "icon": "interviews", "subtitle": "Interview feedback records available.", "trend_placeholder": "Live source", "status_color": "#7c3aed"},
            {"title": "Departments", "value": len(departments), "icon": "departments", "subtitle": "Departments represented in hiring data.", "trend_placeholder": "Live source", "status_color": "#0f766e"},
        ],
        columns=3,
    )
    section_cols = st.columns(2, gap="large")
    with section_cols[0]:
        st.markdown("#### Department summary")
        if departments.empty:
            render_empty_state("No department summary.", "No department summary is available yet.", icon="departments", height=150)
        else:
            st.dataframe(departments, hide_index=True, use_container_width=True, height=250)
    with section_cols[1]:
        st.markdown("#### Hiring & offer summary")
        if candidates.empty or "Status" not in candidates.columns:
            st.info("No candidate data is available yet.")
        else:
            status_counts = candidates["Status"].value_counts().rename_axis("Status").reset_index(name="Candidates")
            render_pie_chart(status_counts, "Status", "Candidates", title="Candidate status mix", height=250)

    chart_cols = st.columns(2, gap="large")
    with chart_cols[0]:
        st.markdown("#### Recruitment funnel")
        if candidates.empty or "Current Stage" not in candidates.columns:
            st.info("Hiring funnel will appear when candidate records are available.")
        else:
            funnel = candidates["Current Stage"].value_counts().rename_axis("Stage").reset_index(name="Candidates")
            render_bar_chart(funnel, "Stage", "Candidates", title="Candidates by stage", height=300, color="#315cf3")
    with chart_cols[1]:
        st.markdown("#### Interview & offer outcomes")
        if interviews.empty or "Result" not in interviews.columns:
            st.info("Interview outcomes will appear when feedback is available.")
        else:
            outcomes = interviews["Result"].value_counts().rename_axis("Outcome").reset_index(name="Interviews")
            render_bar_chart(outcomes, "Outcome", "Interviews", title="Interview outcomes", height=300, color="#18a77a")


def _render_report_table(sources: dict[str, pd.DataFrame]) -> None:
    """Render searchable report data with existing pagination controls."""
    st.markdown("#### Report data")
    report_name = st.selectbox("Report view", list(sources), key="report_view")
    report_frame = sources[report_name]
    search_term = st.text_input("Search report", placeholder="Search within the selected report")
    if search_term and not report_frame.empty:
        contains = report_frame.astype(str).apply(
            lambda column: column.str.contains(search_term, case=False, na=False)
        )
        report_frame = report_frame.loc[contains.any(axis=1)]
    if report_frame.empty:
        st.info("No report rows match the current selection.")
        return
    page_frame, _ = paginate_dataframe(report_frame, page_key="report_current_page", page_size_key="report_page_size")
    st.dataframe(page_frame, hide_index=True, use_container_width=True, height=360)


def _render_export_panel(sources: dict[str, pd.DataFrame]) -> None:
    """Keep the existing downloads and present future actions as UI placeholders."""
    st.markdown("#### Export and delivery")
    st.caption("Available exports use the existing report data. Emailing and scheduling are reserved for backend integration.")
    selected_name = st.selectbox("Export source", list(sources), key="report_export_source")
    source = sources[selected_name]
    exports = dataframe_export_bundle(source, basename=selected_name, title=selected_name)
    download_cols = st.columns(4, gap="medium")
    for column, (format_name, payload) in zip(download_cols, exports.items()):
        file_name, data, mime = payload
        with column:
            st.download_button(f"Export {format_name.upper()}", data, file_name, mime, use_container_width=True)
    with download_cols[-1]:
        st.button("Print report", disabled=True, use_container_width=True)
    action_cols = st.columns(2, gap="medium")
    action_cols[0].button("Email report", disabled=True, use_container_width=True)
    action_cols[1].button("Schedule report", disabled=True, use_container_width=True)
    if not has_openpyxl() or not has_reportlab():
        st.caption("Additional export formats are enabled when their optional packages are installed.")


def render_page() -> None:
    """Render the reporting workspace while retaining existing report exports."""
    apply_design_system()
    render_page_header("Reports", "Generate recruitment reports and export analytics.", "Reports")
    render_filter_context()

    try:
        with loading_scope("Fetching recruitment data..."):
            sources = _report_sources()
    except Exception:  # noqa: BLE001 - keep the page usable instead of crashing
        render_error_state(
            "Unable to load reports",
            "Something went wrong while preparing report data.",
        )
        return

    candidates = sources.get("Candidate Pipeline Report", pd.DataFrame())
    generated = _render_report_filters(candidates)
    if generated or "report_generated_at" not in st.session_state:
        st.session_state["report_generated_at"] = datetime.now()

    st.divider()
    _render_status()
    _render_preview(sources)
    st.divider()
    _render_report_table(sources)
    st.divider()
    _render_export_panel(sources)


if __name__ == "__main__":
    st.set_page_config(page_title="Reports | HireFlow Analytics", layout="wide")
    render_page()
