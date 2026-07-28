"""Reports page for HireFlow Analytics."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from components.filters import render_filter_context
from backend.utils.candidates import load_candidates
from backend.utils.interviews import load_interviews
from utils.analytics import department_breakdown
from utils.exporters import dataframe_export_bundle, has_openpyxl, has_reportlab


def _apply_page_style() -> None:
    st.markdown(
        """
        <style>
        .block-container {
            max-width: 1440px;
            padding-top: 1.5rem;
            padding-bottom: 2.5rem;
        }
        .hf-breadcrumb {
            color: #667085;
            font-size: 0.92rem;
            margin-bottom: 0.35rem;
        }
        .hf-page-title {
            color: #101828;
            font-size: 2.1rem;
            font-weight: 700;
            margin-bottom: 0.35rem;
        }
        .hf-page-subtitle {
            color: #475467;
            font-size: 1rem;
            margin-bottom: 1rem;
        }
        .hf-report-card {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 16px;
            padding: 1.25rem;
            margin-bottom: 1rem;
        }
        .hf-report-title {
            color: #101828;
            font-size: 1rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
        }
        .hf-report-description {
            color: #475467;
            font-size: 0.95rem;
            line-height: 1.6;
            margin-bottom: 1rem;
        }
        .hf-button-disabled {
            background: #e2e8f0;
            border: none;
            border-radius: 8px;
            color: #475467;
            padding: 0.75rem 1rem;
            cursor: not-allowed;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def _render_header() -> None:
    st.markdown('<div class="hf-breadcrumb">Dashboard &gt; Reports</div>', unsafe_allow_html=True)
    st.markdown('<div class="hf-page-title">Reports</div>', unsafe_allow_html=True)
    st.markdown(
        (
            '<div class="hf-page-subtitle">'
            'Report exports and insights will be enabled once backend reporting data is available.'
            '</div>'
        ),
        unsafe_allow_html=True,
    )


def _report_sources() -> dict[str, pd.DataFrame]:
    """Load the dataframes used by the export cards."""
    candidates = load_candidates()
    interviews = load_interviews()
    departments = department_breakdown(candidates)
    return {
        "Candidate Pipeline Report": candidates,
        "Interview Feedback Report": interviews,
        "Department Hiring Report": departments,
    }


def _render_export_card(title: str, description: str, df: pd.DataFrame, basename: str) -> None:
    """Render a report card with download buttons for the available formats."""
    st.markdown(
        f'<div class="hf-report-card">'
        f'<div class="hf-report-title">{title}</div>'
        f'<div class="hf-report-description">{description}</div>',
        unsafe_allow_html=True,
    )

    formats = dataframe_export_bundle(df, basename=basename, title=title, subtitle=description)
    button_columns = st.columns(len(formats))
    for column, (format_name, payload) in zip(button_columns, formats.items()):
        file_name, data, mime = payload
        with column:
            st.download_button(
                label=f"Download {format_name.upper()}",
                data=data,
                file_name=file_name,
                mime=mime,
                use_container_width=True,
            )

    if not has_openpyxl() or not has_reportlab():
        supported = ["CSV"]
        if has_openpyxl():
            supported.append("Excel")
        if has_reportlab():
            supported.append("PDF")
        st.caption(f"Available exports: {', '.join(supported)}")

    st.markdown("</div>", unsafe_allow_html=True)


def render_page() -> None:
    _apply_page_style()
    _render_header()
    render_filter_context()
    st.caption("Use the buttons below to export live report data in CSV, Excel, or PDF format.")

    report_sources = _report_sources()
    for title, df in report_sources.items():
        if title == "Candidate Pipeline Report":
            description = "Summarize candidate progress and stage performance."
        elif title == "Interview Feedback Report":
            description = "Review interview outcomes, ratings, and reviewer patterns."
        else:
            description = "Track department-level hiring balance and capacity."
        _render_export_card(title, description, df, basename=title)


if __name__ == "__main__":
    st.set_page_config(page_title="Reports | HireFlow Analytics", layout="wide")
    render_page()
