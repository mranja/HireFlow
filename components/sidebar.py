"""Sidebar utilities for the Streamlit application shell."""

from __future__ import annotations

from collections.abc import Mapping, Sequence

import streamlit as st

from components.filters import GlobalFilterOptions, render_global_filters

PAGE_OPTIONS = (
    "Dashboard",
    "Candidates",
    "Interviews",
    "Departments",
    "Analytics",
    "Reports",
)

PAGE_LABELS = {
    "Dashboard": "▦  Dashboard",
    "Candidates": "♟  Candidates",
    "Interviews": "▣  Interviews",
    "Departments": "▤  Departments",
    "Analytics": "▥  Analytics",
    "Reports": "▧  Reports",
}


def render_sidebar(
    filter_options: GlobalFilterOptions | Mapping[str, Sequence[object]] | None = None,
) -> str:
    """Render persistent navigation and the shared global filter panel."""
    with st.sidebar:
        st.markdown("# HireFlow")
        st.caption("Recruitment Engine")
        st.button(
            "＋  Add Candidate",
            type="primary",
            use_container_width=True,
            on_click=lambda: st.session_state.update(
                hireflow_sidebar_nav="Candidates",
                show_candidate_form=True,
            ),
        )
        st.divider()
        selected_page = st.radio(
            "Navigation",
            options=PAGE_OPTIONS,
            index=0,
            key="hireflow_sidebar_nav",
            format_func=lambda page: PAGE_LABELS[page],
            label_visibility="collapsed",
        )
        st.divider()
        with st.expander("Workspace filters"):
            render_global_filters(filter_options)
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.caption("?  Support")
        st.caption("♧  Notifications")
    return selected_page
