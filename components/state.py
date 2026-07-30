"""Reusable loading, empty, and error state components for HireFlow Analytics.

These primitives centralize the placeholder UI patterns that were previously
duplicated (with slightly different markup and CSS) across Dashboard,
Candidates, Interviews, Departments, Analytics, and Reports. Every page should
render its "waiting for backend" and "something went wrong" states through
these functions instead of inlining HTML.
"""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager
from html import escape

import streamlit as st


def _safe(value: str) -> str:
    """Escape text before it is placed inside an unsafe HTML block."""
    return escape(str(value), quote=True)


@contextmanager
def loading_scope(message: str = "Loading data...") -> Iterator[None]:
    """Wrap a section that will perform real work (I/O, computation) with a
    consistent spinner message. Use this around real loads (CSV reads, future
    API calls) rather than around static placeholder markup.
    """
    with st.spinner(message):
        yield


def render_loading_state(message: str = "Loading data...", *, height: int = 160) -> None:
    """Render a static loading placeholder card for sections that render
    before their real data source is wired up (e.g. a chart or table slot).
    """
    st.markdown(
        f"""
        <div class="hf-loading-state" style="min-height:{height}px;">
            <div class="hf-loading-spinner" aria-hidden="true"></div>
            <div class="hf-loading-text">{_safe(message)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_empty_state(
    title: str,
    description: str = "Data will appear here after backend integration.",
    *,
    icon: str = "🗂️",
    height: int | None = None,
) -> None:
    """Render a standard empty-state card used whenever a list, table, or
    chart currently has nothing to display.
    """
    height_style = f"min-height:{height}px;" if height else ""
    st.markdown(
        f"""
        <div class="hf-empty-state" style="{height_style}">
            <div class="hf-empty-icon" aria-hidden="true">{_safe(icon)}</div>
            <div class="hf-empty-title">{_safe(title)}</div>
            <div class="hf-empty-description">{_safe(description)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_error_state(
    title: str = "Unable to load data",
    description: str = "Something went wrong while preparing this section.",
    *,
    help_text: str = "Try refreshing the page. If the problem continues, contact support.",
    retry_label: str = "Retry",
    key: str | None = None,
) -> None:
    """Render a standard error card with a disabled retry action.

    The retry button is intentionally non-functional (per the frontend-only
    scope of this pass); wiring it to an actual retry handler is listed under
    future backend integration points.
    """
    st.markdown(
        f"""
        <div class="hf-error-state">
            <div class="hf-error-icon" aria-hidden="true">⚠</div>
            <div class="hf-error-title">{_safe(title)}</div>
            <div class="hf-error-description">{_safe(description)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    action_col, help_col = st.columns([1, 3], gap="small")
    with action_col:
        st.button(
            retry_label,
            disabled=True,
            use_container_width=True,
            key=key or f"retry_{_safe(title)}",
            help="Retry will be enabled once backend integration is complete.",
        )
    with help_col:
        st.caption(help_text)