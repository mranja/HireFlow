"""Reusable KPI card components for HireFlow Analytics."""

from __future__ import annotations

from html import escape
from typing import Any, Sequence

import streamlit as st


def _apply_metrics_style() -> None:
    """Inject shared styles for KPI cards."""
    st.markdown(
        """
        <style>
        .hf-kpi-card {
            background: linear-gradient(135deg, var(--hf-surface) 0%, var(--hf-surface-container) 100%) !important;
            border: 1px solid var(--hf-border) !important;
            border-radius: 14px !important;
            padding: 1rem 1.1rem !important;
            min-height: 128px !important;
            box-shadow: var(--hf-card-shadow) !important;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }
        .hf-kpi-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 0.4rem;
        }
        .hf-kpi-title {
            color: var(--hf-text-secondary) !important;
            font-size: 11px !important;
            font-weight: 600 !important;
            letter-spacing: 0.04em !important;
            text-transform: uppercase !important;
        }
        .hf-kpi-icon {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 30px;
            height: 30px;
            border-radius: 10px;
            background: var(--hf-info-bg);
            color: var(--hf-primary);
            font-size: 0.95rem;
        }
        .hf-kpi-body {
            display: flex;
            align-items: baseline;
            gap: 0.5rem;
            margin-top: 0.2rem;
            flex-wrap: wrap;
        }
        .hf-kpi-value {
            color: var(--hf-text-primary) !important;
            font-size: 1.5rem !important;
            font-weight: 700 !important;
            font-feature-settings: "tnum" !important;
            font-variant-numeric: tabular-nums !important;
            line-height: 1.1 !important;
        }
        .hf-kpi-trend {
            font-size: 11px !important;
            font-weight: 600 !important;
            display: inline-flex;
            align-items: center;
            padding: 2px 7px;
            border-radius: 999px !important;
        }
        .hf-kpi-subtitle {
            color: var(--hf-text-secondary) !important;
            font-size: 0.82rem !important;
            line-height: 1.35 !important;
            margin-top: 0.35rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_kpi_card(
    title: str,
    value: str | int,
    icon: str,
    subtitle: str = "Waiting for backend integration.",
    trend_placeholder: str | None = None,
    status_color: str = "#2563eb",
) -> None:
    """Render a reusable KPI card with a clean, corporate minimal layout."""
    _apply_metrics_style()

    trend = trend_placeholder or "Live"
    trend_html = ""
    if "▲" in trend or "+" in trend or "up" in trend.lower():
        trend_html = f'<span class="hf-kpi-trend" style="background: var(--hf-success-bg); color: var(--hf-success);">{escape(trend)}</span>'
    elif "▼" in trend or "-" in trend or "down" in trend.lower():
        trend_html = f'<span class="hf-kpi-trend" style="background: var(--hf-danger-bg); color: var(--hf-danger);">{escape(trend)}</span>'
    else:
        trend_html = f'<span class="hf-kpi-trend" style="background: var(--hf-surface-container); color: var(--hf-text-secondary);">{escape(trend)}</span>'

    st.markdown(
        f"""
        <div class="hf-kpi-card">
            <div class="hf-kpi-header">
                <span class="hf-kpi-title">{escape(title)}</span>
                <span class="hf-kpi-icon">{icon}</span>
            </div>
            <div class="hf-kpi-body">
                <span class="hf-kpi-value">{value}</span>
                {trend_html}
            </div>
            <div class="hf-kpi-subtitle">{escape(subtitle)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )



def render_kpi_grid(kpi_items: Sequence[dict[str, Any]], columns: int = 3) -> None:
    """Render a responsive grid of KPI cards from a sequence of dictionaries."""
    if not kpi_items:
        st.caption("No dashboard data available.")
        return

    card_columns = st.columns(columns, gap="large")
    for column, item in zip(card_columns, kpi_items):
        with column:
            render_kpi_card(
                title=str(item.get("title", "Metric")),
                value=str(item.get("value", "0")),
                icon=str(item.get("icon", "📊")),
                subtitle=str(item.get("subtitle", "Waiting for backend integration.")),
                trend_placeholder=str(item.get("trend_placeholder", "Awaiting data")),
                status_color=str(item.get("status_color", "#2563eb")),
            )

