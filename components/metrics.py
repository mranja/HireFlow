"""Reusable KPI card components for HireFlow Analytics."""

from __future__ import annotations

from typing import Any, Sequence

import streamlit as st


def _apply_metrics_style() -> None:
    """Inject shared styles for KPI cards."""
    st.markdown(
        """
        <style>
        .hf-kpi-card {
            background: #ffffff;
            border: 1px solid #d9ddea;
            border-radius: 12px;
            padding: 1.1rem;
            min-height: 145px;
            box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
        }
        .hf-kpi-icon {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 34px;
            height: 34px;
            border-radius: 9px;
            background: rgba(37, 99, 235, 0.08);
            color: #2563eb;
            font-size: 1.1rem;
            margin-bottom: 0.75rem;
        }
        .hf-kpi-title {
            color: #101828;
            font-size: 0.74rem;
            font-weight: 700;
            letter-spacing: .035em;
            text-transform: uppercase;
        }
        .hf-kpi-subtitle {
            color: #475467;
            font-size: 0.84rem;
            line-height: 1.5;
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
    """Render a reusable KPI card with a placeholder-friendly layout."""
    _apply_metrics_style()

    st.markdown(
        f"""
        <div class="hf-kpi-card" style="border-left: 4px solid {status_color};">
            <div class="hf-kpi-icon" style="background: {status_color}12; color: {status_color};">{icon}</div>
            <div class="hf-kpi-title">{title}</div>
            <div class="hf-kpi-subtitle">{subtitle}</div>
            <div style="color:#172033;font-size:1.35rem;font-weight:750;line-height:1.1;margin:.65rem 0 .2rem;">{value}</div>
            <div style="color:{status_color};font-size:.78rem;font-weight:650;">{trend_placeholder or "Awaiting data"}</div>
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
