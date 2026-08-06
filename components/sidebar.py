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
    "Settings",
)

PAGE_ICONS = {
    "Dashboard": "📊",
    "Candidates": "👤",
    "Interviews": "🗓",
    "Departments": "🏢",
    "Analytics": "📈",
    "Reports": "📄",
    "Settings": "⚙️",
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
            '<span><strong>HireFlow</strong><small>Recruitment Engine</small></span>'
            '</div>',
            unsafe_allow_html=True,
        )

        # ── Add Candidate CTA ─────────────────────────────────────────
        st.button(
            "+ Add Candidate",
            type="primary",
            use_container_width=True,
            on_click=lambda: st.session_state.update(
                hireflow_sidebar_nav="Candidates",
                show_candidate_form=True,
            ),
        )

        st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

        # ── Navigation ────────────────────────────────────────────────
        # Build labelled options with icon prefix
        labelled_options = [f"{PAGE_ICONS.get(p, '')}  {p}" for p in PAGE_OPTIONS]
        label_to_page = dict(zip(labelled_options, PAGE_OPTIONS))

        # Preserve selection using the raw page name key
        current_page = normalize_page_selection(
            st.session_state.get("hireflow_sidebar_nav", "Dashboard")
        )
        # Find the matching labelled option
        current_label_idx = 0
        for i, page in enumerate(PAGE_OPTIONS):
            if page == current_page:
                current_label_idx = i
                break

        selected_label = st.radio(
            "Navigation",
            options=labelled_options,
            index=current_label_idx,
            key="hireflow_sidebar_nav_labelled",
            label_visibility="collapsed",
        )
        selected_page = normalize_page_selection(label_to_page[selected_label])
        # Sync back to the canonical key used by app.py routing
        st.session_state["hireflow_sidebar_nav"] = selected_page

        st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

        # ── Workspace filters (collapsed) ─────────────────────────────
        with st.expander("Workspace filters"):
            render_global_filters(filter_options)

        # ── Bottom links ──────────────────────────────────────────────
        st.markdown("<div style='flex:1; min-height:2rem'></div>", unsafe_allow_html=True)

        current_theme = st.session_state.get("theme", "light")
        theme_btn_label = "🌙 Dark Mode" if current_theme == "light" else "☀️ Light Mode"
        if st.button(theme_btn_label, key="hf_sidebar_theme_toggle", use_container_width=True):
            st.session_state["theme"] = "dark" if current_theme == "light" else "light"
            st.rerun()

        st.markdown(
            '<div class="hf-sidebar-footer" style="display:flex; justify-content:space-between; font-size:12px; margin-top:0.75rem; padding:0 0.25rem;">'
            '<span style="cursor:pointer;">🛟 Support</span>'
            '<span style="cursor:pointer;" onclick="window.location.reload();">🚪 Log Out</span>'
            '</div>',
            unsafe_allow_html=True,
        )

    return selected_page
