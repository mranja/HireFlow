"""Sidebar utilities for the Streamlit application shell."""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence

import streamlit as st

from components.filters import GlobalFilterOptions, render_global_filters
from components.icons import get_icon

PAGE_OPTIONS = (
    "Dashboard",
    "Candidates",
    "Interviews",
    "Departments",
    "Analytics",
    "Reports",
    "Recruitment Pipeline",
    "Settings",
)

PAGE_ICON_NAMES = {
    "Dashboard": "dashboard",
    "Candidates": "candidates",
    "Interviews": "interviews",
    "Departments": "departments",
    "Analytics": "analytics",
    "Reports": "reports",
    "Recruitment Pipeline": "pipeline",
    "Settings": "settings",
}


def normalize_page_selection(page: object) -> str:
    """Return a safe sidebar page choice for the app router."""
    if not isinstance(page, str):
        return "Dashboard"

    normalized_page = page.strip()
    if normalized_page in PAGE_OPTIONS:
        return normalized_page
    return "Dashboard"


def render_sidebar(
    filter_options: GlobalFilterOptions | Mapping[str, Sequence[object]] | None = None,
    on_logout: Callable[[], None] | None = None,
) -> str:
    """Render persistent navigation, theme toggle, and the shared global filter panel."""
    st.session_state.setdefault("theme", "light")
    st.session_state.setdefault("hireflow_sidebar_nav", "Dashboard")
    st.session_state.setdefault("show_candidate_form", False)

    with st.sidebar:
        # ── Brand header ──────────────────────────────────────────────
        st.markdown(
            '<div class="hf-brand">'
            '<span class="hf-brand-mark">HF</span>'
            '<span><strong>HireFlow</strong><small>Recruitment Workspace</small></span>'
            '</div>',
            unsafe_allow_html=True,
        )

        # ── Add Candidate CTA ─────────────────────────────────────────
        plus_icon_html = get_icon("plus", size=16, color="#ffffff")
        if st.button(
            "Add Candidate",
            type="primary",
            use_container_width=True,
            on_click=lambda: st.session_state.update(
                hireflow_sidebar_nav="Candidates",
                show_candidate_form=True,
            ),
        ):
            pass

        st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

        # ── Navigation ────────────────────────────────────────────────
        current_page = normalize_page_selection(
            st.session_state.get("hireflow_sidebar_nav", "Dashboard")
        )
        current_label_idx = 0
        for i, page in enumerate(PAGE_OPTIONS):
            if page == current_page:
                current_label_idx = i
                break

        # Radio navigation with clear text
        selected_page_name = st.radio(
            "Navigation",
            options=PAGE_OPTIONS,
            index=current_label_idx,
            key="hireflow_sidebar_nav_radio",
            label_visibility="collapsed",
        )
        selected_page = normalize_page_selection(selected_page_name)
        st.session_state["hireflow_sidebar_nav"] = selected_page

        st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

        # ── Workspace filters (collapsed) ─────────────────────────────
        with st.expander("Workspace filters"):
            render_global_filters(filter_options)

        # ── Bottom links & theme toggle ──────────────────────────────
        st.markdown("<div style='flex:1; min-height:1.5rem'></div>", unsafe_allow_html=True)

        current_theme = st.session_state.get("theme", "light")
        theme_icon_name = "moon" if current_theme == "light" else "sun"
        theme_btn_label = "Dark Mode" if current_theme == "light" else "Light Mode"

        if st.button(theme_btn_label, key="hf_sidebar_theme_toggle", use_container_width=True):
            st.session_state["theme"] = "dark" if current_theme == "light" else "light"
            st.rerun()

        logout_icon = get_icon("logout", size=14, color="var(--hf-text-secondary)")
        help_icon = get_icon("help", size=14, color="var(--hf-text-secondary)")
        
        st.markdown(
            f"""
            <div class="hf-sidebar-footer" style="display:flex; justify-content:space-between; font-size:12px; margin-top:0.75rem; padding:0 0.25rem;">
                <span style="cursor:pointer; display:inline-flex; align-items:center; gap:5px;">{help_icon} Support</span>
                <span style="cursor:pointer; display:inline-flex; align-items:center; gap:5px;" onclick="window.location.reload();">{logout_icon} Session Active</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if st.button("Sign Out", key="hf_sidebar_logout", use_container_width=True):
            if on_logout:
                on_logout()
            st.rerun()

    return selected_page
