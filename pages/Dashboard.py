"""Overview dashboard page for HireFlow Analytics."""

from __future__ import annotations

import streamlit as st

from components.filters import render_filter_context
from components.metrics import render_kpi_grid
from components.states import loading_scope, render_empty_state, render_error_state
from components.ui import apply_design_system


def _apply_page_style() -> None:
    """Apply the handful of Dashboard-specific styles not already covered by
    the shared design system in ``components.ui.apply_design_system``.
    """
    st.markdown(
        """
        <style>
        .block-container { max-width: 1440px; }
        .hf-pill {
            display: inline-block;
            margin-top: 0.75rem;
            padding: 0.3rem 0.6rem;
            border-radius: 999px;
            background: #f5f7fb;
            color: #344054;
            font-size: 0.78rem;
            font-weight: 600;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def _render_header() -> None:
    st.markdown('<div class="hf-breadcrumb">Home &gt; Dashboard</div>', unsafe_allow_html=True)
    st.markdown('<div class="hf-page-title">Recruitment Analytics</div>', unsafe_allow_html=True)
    st.markdown(
        (
            '<div class="hf-page-subtitle">'
            'Track your hiring performance and pipeline efficiency.'
            '</div>'
        ),
        unsafe_allow_html=True,
    )

    header_col, action_col = st.columns([3.2, 1.1], gap="small")
    with header_col:
        st.caption(
            "Welcome back, HR leadership team. The dashboard is prepared for live recruitment metrics once backend integration is enabled."
        )
    with action_col:
        st.caption("Last updated: Awaiting backend sync")
        st.button("Refresh", disabled=True, use_container_width=True)


def _render_kpi_section() -> None:
    kpi_items = [
        {
            "title": "Total Candidates",
            "value": "0",
            "icon": "👥",
            "subtitle": "Placeholder KPI for future candidate volume.",
            "trend_placeholder": "Pending data",
            "status_color": "#2563eb",
        },
        {
            "title": "Active Recruiters",
            "value": "0",
            "icon": "🤝",
            "subtitle": "Placeholder KPI for team availability.",
            "trend_placeholder": "Pending data",
            "status_color": "#7c3aed",
        },
        {
            "title": "Open Positions",
            "value": "0",
            "icon": "💼",
            "subtitle": "Placeholder KPI for current hiring demand.",
            "trend_placeholder": "Pending data",
            "status_color": "#0f766e",
        },
        {
            "title": "Scheduled Interviews",
            "value": "0",
            "icon": "📅",
            "subtitle": "Placeholder KPI for interview load.",
            "trend_placeholder": "Pending data",
            "status_color": "#ea580c",
        },
        {
            "title": "Departments",
            "value": "0",
            "icon": "🏢",
            "subtitle": "Placeholder KPI for hiring coverage.",
            "trend_placeholder": "Pending data",
            "status_color": "#db2777",
        },
        {
            "title": "Offers Released",
            "value": "0",
            "icon": "🎯",
            "subtitle": "Placeholder KPI for offer activity.",
            "trend_placeholder": "Pending data",
            "status_color": "#16a34a",
        },
    ]
    render_kpi_grid(kpi_items, columns=3)


def _render_analytics_placeholders() -> None:
    with st.container():
        analytics_cols = st.columns(3, gap="large")
        placeholder_cards = [
            (
                "Recruitment Trend",
                "The recruitment trend view will appear once historical hiring data is available.",
            ),
            (
                "Hiring Funnel",
                "The funnel breakdown will render after candidate pipeline metrics are connected.",
            ),
            (
                "Department Distribution",
                "This section will display department-wise hiring balance when backend analytics are ready.",
            ),
        ]

        for column, (title, description) in zip(analytics_cols, placeholder_cards):
            with column:
                render_empty_state(title, description, icon="📊", height=190)


def _render_activity_sections() -> None:
    st.divider()
    activity_tab, interviews_tab, candidates_tab = st.tabs(
        ["Recent Activity", "Upcoming Interviews", "Recent Candidates"]
    )
    with activity_tab:
        render_empty_state(
            "No recent activity available.",
            "Activity feed entries will appear after workflow events are connected.",
            icon="🕒",
        )
    with interviews_tab:
        render_empty_state(
            "No upcoming interviews.",
            "Interview scheduling data will display here after backend integration.",
            icon="📅",
        )
    with candidates_tab:
        render_empty_state(
            "No candidates available.",
            "Candidate activity will show up once the data layer is connected.",
            icon="👥",
        )


def render_page() -> None:
    """Render the dashboard layout with placeholder sections for future integration."""
    _apply_page_style()
    apply_design_system()
    _render_header()
    render_filter_context()
    st.divider()

    try:
        with loading_scope("Loading dashboard..."):
            st.markdown('<div class="hf-section-title">KPI Overview</div>', unsafe_allow_html=True)
            _render_kpi_section()
    except Exception:  # noqa: BLE001 - surface a friendly card instead of a crash
        render_error_state(
            "Unable to load dashboard",
            "Something went wrong while preparing the KPI overview.",
        )
        return

    st.divider()
    st.markdown('<div class="hf-section-title">Analytics Overview</div>', unsafe_allow_html=True)
    _render_analytics_placeholders()

    _render_activity_sections()


if __name__ == "__main__":
    st.set_page_config(page_title="Dashboard | HireFlow Analytics", layout="wide")
    render_page()