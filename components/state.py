"""Reusable loading, empty, and error state components for HireFlow Analytics.

Provides consistent placeholder UI patterns using SVG vector icons across all pages.
"""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager
from html import escape

import streamlit as st

from components.icons import get_icon


def _safe(value: str) -> str:
    """Escape text before it is placed inside an unsafe HTML block."""
    return escape(str(value), quote=True)


@contextmanager
def loading_scope(message: str = "Loading data...") -> Iterator[None]:
    """Wrap a section that will perform real work with a consistent spinner message."""
    with st.spinner(message):
        yield


def render_loading_state(message: str = "Loading data...", *, height: int = 160) -> None:
    """Render a static loading placeholder card."""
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
    description: str = "Data will appear here as activity progresses.",
    *,
    icon: str = "info",
    height: int | None = None,
) -> None:
    """Render a standard empty-state card used whenever a list, table, or chart has nothing to display."""
    height_style = f"min-height:{height}px;" if height else ""
    icon_svg = get_icon(icon, size=24, color="var(--hf-text-secondary)")
    st.markdown(
        f"""
        <div class="hf-empty-state" style="{height_style}">
            <div class="hf-empty-icon" aria-hidden="true">{icon_svg}</div>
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
    """Render a standard error card."""
    alert_icon = get_icon("alert", size=24, color="var(--hf-danger)")
    st.markdown(
        f"""
        <div class="hf-error-state">
            <div class="hf-error-icon" aria-hidden="true">{alert_icon}</div>
            <div class="hf-error-title">{_safe(title)}</div>
            <div class="hf-error-description">{_safe(description)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    action_col, help_col = st.columns([1, 3], gap="small")
    with action_col:
        if st.button(
            retry_label,
            use_container_width=True,
            key=key or f"retry_{_safe(title)}",
        ):
            st.rerun()
    with help_col:
        st.caption(help_text)