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


def render_sidebar(
    filter_options: GlobalFilterOptions | Mapping[str, Sequence[object]] | None = None,
) -> str:
    """Render persistent navigation and the shared global filter panel."""
    with st.sidebar:
        st.title("HireFlow Analytics")
        st.caption("Recruitment analytics workspace")
        st.divider()
        selected_page = st.radio(
            "Navigation",
            options=PAGE_OPTIONS,
            index=0,
            key="hireflow_sidebar_nav",
        )
        st.divider()
        render_global_filters(filter_options)
    return selected_page
