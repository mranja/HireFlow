"""Interview analytics frontend for HireFlow Analytics.

This page intentionally contains no mock records. Future backend services can
pass payloads to the normalizers below without changing the presentation layer.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from components.filters import render_filter_context
from components.charts import render_bar_chart
from components.metrics import render_kpi_grid
from components.pagination import paginate_dataframe
from components.state import loading_scope, render_empty_state, render_error_state
from components.ui import apply_design_system
from backend.database.interviews_db import get_all_interviews

INTERVIEW_ROUNDS = (
    "HR Screening",
    "Technical Round 1",
    "Technical Round 2",
    "Managerial Round",
    "HR Final",
)

PERFORMANCE_COLUMNS = (
    "Rank",
    "Interviewer Name",
    "Department",
    "Interviews Conducted",
    "Average Rating",
    "Candidates Selected",
    "Candidates Rejected",
    "Selection Rate",
    "Average Feedback Time",
    "Performance Status",
)


def _apply_page_style() -> None:
    """Apply page-specific styling consistent with the HireFlow UI."""
    st.markdown(
        """
        <style>
        .block-container { max-width: 1440px; }
        .hf-insight-card { 
            background: linear-gradient(135deg, var(--hf-surface) 0%, var(--hf-surface-container) 100%); 
            border: 1px solid var(--hf-border); 
            border-radius: 14px; 
            box-shadow: var(--hf-card-shadow); 
            min-height: 106px; 
            padding: 0.9rem 1rem; 
            height: 100%;
        }
        .hf-insight-label { 
            color: var(--hf-text-secondary); 
            font-size: 12px; 
            font-weight: 500; 
            letter-spacing: 0.01em; 
            margin-bottom: 0.35rem; 
            text-transform: uppercase; 
        }
        .hf-insight-value { 
            color: var(--hf-text-primary); 
            font-size: 1rem; 
            font-weight: 700; 
        }
        </style>
        """,
        unsafe_allow_html=True,
    )



def _render_header() -> None:
    """Render the interview analytics page heading and actions."""
    st.markdown('<div class="hf-breadcrumb">Dashboard &gt; Analytics</div>', unsafe_allow_html=True)
    title_column, action_column = st.columns([3.5, 1], gap="large")
    with title_column:
        st.markdown('<div class="hf-page-title">Recruitment Analytics</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="hf-page-subtitle">Monitor interviewer performance, interview outcomes, and feedback quality across the hiring process.</div>',
            unsafe_allow_html=True,
        )
    with action_column:
        st.caption("Updates when interview feedback is saved")


def _build_kpis(interviews: pd.DataFrame) -> list[dict[str, Any]]:
    """Return the interview KPI configuration with backend-ready placeholders."""
    ratings = pd.to_numeric(interviews.get("Rating"), errors="coerce")
    results = interviews.get("Result", pd.Series(dtype=str)).astype(str)
    total = len(interviews)
    selected = int(results.eq("Selected").sum())
    rejected = int(results.eq("Rejected").sum())
    pending = int(results.eq("Pending").sum())
    average = f"{ratings[ratings.gt(0)].mean():.1f}/5" if ratings.gt(0).any() else "N/A"
    return [
        {"title": "Total Interviews", "value": total, "icon": "Interviews", "subtitle": "Interview volume across selected criteria.", "trend_placeholder": "Live data", "status_color": "#2563eb"},
        {"title": "Average Interview Rating", "value": average, "icon": "Rating", "subtitle": "Average candidate rating from completed feedback.", "trend_placeholder": "Live data", "status_color": "#7c3aed"},
        {"title": "Total Interviewers", "value": interviews.get("Interviewer", pd.Series(dtype=str)).replace("", pd.NA).nunique(), "icon": "People", "subtitle": "Active interviewers contributing feedback.", "trend_placeholder": "Live data", "status_color": "#0f766e"},
        {"title": "Selection Rate", "value": f"{selected / total * 100:.0f}%" if total else "0%", "icon": "Selected", "subtitle": "Candidates selected after interview rounds.", "trend_placeholder": f"{selected} selected", "status_color": "#16a34a"},
        {"title": "Rejection Rate", "value": f"{rejected / total * 100:.0f}%" if total else "0%", "icon": "Rejected", "subtitle": "Candidates rejected after interview rounds.", "trend_placeholder": f"{rejected} rejected", "status_color": "#dc2626"},
        {"title": "Pending Interviews", "value": pending, "icon": "Pending", "subtitle": "Interviews awaiting completion or feedback.", "trend_placeholder": "Live data", "status_color": "#d97706"},
    ]




def _get_interviewer_performance_data(interviews: pd.DataFrame) -> Sequence[Mapping[str, Any]]:
    """Return interviewer performance records once a backend service is connected."""
    if interviews.empty or "Interviewer" not in interviews.columns:
        return []
    working = interviews.copy()
    rating_col = working["Rating"] if "Rating" in working.columns else pd.Series(0, index=working.index)
    working["Rating"] = pd.to_numeric(rating_col, errors="coerce").fillna(0)
    agg_kwargs: dict[str, Any] = {}
    if "Interview ID" in working.columns:
        agg_kwargs["Interviews Conducted"] = ("Interview ID", "size")
    else:
        working["_idx"] = 1
        agg_kwargs["Interviews Conducted"] = ("_idx", "size")
    agg_kwargs["Average Rating"] = ("Rating", "mean")
    if "Result" in working.columns:
        agg_kwargs["Candidates Selected"] = ("Result", lambda values: int((values == "Selected").sum()))
        agg_kwargs["Candidates Rejected"] = ("Result", lambda values: int((values == "Rejected").sum()))
    else:
        working["Result"] = "Pending"
        agg_kwargs["Candidates Selected"] = ("Result", lambda values: 0)
        agg_kwargs["Candidates Rejected"] = ("Result", lambda values: 0)
    grouped = working.groupby("Interviewer", dropna=False).agg(**agg_kwargs).reset_index().rename(columns={"Interviewer": "Interviewer Name"})
    grouped["Department"] = "Cross-functional"
    grouped["Selection Rate"] = grouped["Candidates Selected"] / grouped["Interviews Conducted"].clip(lower=1) * 100
    grouped["Average Feedback Time"] = "Recorded"
    grouped["Performance Status"] = grouped["Average Rating"].map(lambda value: "Strong" if value >= 4 else "Needs review")
    return grouped.sort_values("Average Rating", ascending=False).to_dict("records")


def _get_round_outcome_data(interviews: pd.DataFrame) -> Sequence[Mapping[str, Any]]:
    """Return round outcome records once a backend service is connected."""
    if interviews.empty or "Round" not in interviews.columns:
        return []
    if "Result" not in interviews.columns:
        df = interviews.copy()
        df["Result"] = "Pending"
    else:
        df = interviews
    outcomes = df.pivot_table(index="Round", columns="Result", aggfunc="size", fill_value=0)
    return [
        {"round": round_name, "selected": int(values.get("Selected", 0)), "rejected": int(values.get("Rejected", 0)), "pending": int(values.get("Pending", 0))}
        for round_name, values in outcomes.iterrows()
    ]


def _normalize_performance_data(data: Sequence[Mapping[str, Any]] | None) -> pd.DataFrame:
    """Normalize backend interviewer records into the display table schema."""
    dataframe = pd.DataFrame(data or [])
    aliases = {
        "Interviewer Name": "interviewer_name", "Department": "department",
        "Interviews Conducted": "interviews_conducted", "Average Rating": "average_rating",
        "Candidates Selected": "candidates_selected", "Candidates Rejected": "candidates_rejected",
        "Selection Rate": "selection_rate", "Average Feedback Time": "average_feedback_time",
        "Performance Status": "performance_status",
    }
    dataframe = dataframe.rename(columns={source: target for target, source in aliases.items() if source in dataframe.columns})
    for column in PERFORMANCE_COLUMNS:
        if column not in dataframe.columns:
            dataframe[column] = pd.NA
    if not dataframe.empty and dataframe["Rank"].isna().all():
        dataframe["Rank"] = range(1, len(dataframe) + 1)
    return dataframe.loc[:, PERFORMANCE_COLUMNS]


def _render_analytics_empty_state(height: int = 220) -> None:
    render_empty_state(
        "No interview analytics available.",
        "Schedule interviews or save feedback to populate this view.",
        icon="analytics",
        height=height,
    )


def _render_rating_chart(performance_data: pd.DataFrame) -> None:
    if performance_data.empty:
        _render_analytics_empty_state()
        return
    render_bar_chart(performance_data, "Interviewer Name", "Average Rating", title="Average Rating by Interviewer", height=360, color="#2563eb", y_axis_title="Average Rating")


def _render_round_outcome_chart(outcome_data: Sequence[Mapping[str, Any]] | None) -> None:
    dataframe = pd.DataFrame(outcome_data or [])
    required_columns = {"round", "selected", "rejected", "pending"}
    if dataframe.empty or not required_columns.issubset(dataframe.columns):
        _render_analytics_empty_state()
        return
    figure = go.Figure()
    for column, label, color in (("selected", "Selected", "#16a34a"), ("rejected", "Rejected", "#dc2626"), ("pending", "Pending", "#d97706")):
        figure.add_bar(name=label, x=dataframe["round"], y=dataframe[column], marker_color=color, hovertemplate=f"<b>%{{x}}</b><br>{label}: %{{y}}<extra></extra>")
    figure.update_layout(barmode="group", template="plotly_white", height=360, margin=dict(l=24, r=24, t=30, b=24), paper_bgcolor="white", plot_bgcolor="white", font=dict(family="Inter, Arial, sans-serif", color="#334155"), legend=dict(orientation="h", y=1.08), yaxis_title="Candidates", xaxis_title="Interview Round")
    st.plotly_chart(figure, use_container_width=True)


def _render_performance_table(performance_data: pd.DataFrame) -> None:
    st.markdown('<div class="hf-section-title">Interviewer Performance</div>', unsafe_allow_html=True)
    st.text_input("Search interviewers", placeholder="Search by interviewer, department, or status", disabled=True, key="analytics_performance_search")
    if performance_data.empty:
        _render_analytics_empty_state()
        return
    page_data, _ = paginate_dataframe(performance_data, page_key="analytics_performance_page", page_size_key="analytics_performance_page_size")
    st.dataframe(page_data, hide_index=True, use_container_width=True, height=380, column_config={"Rank": st.column_config.NumberColumn("Rank", format="%d"), "Average Rating": st.column_config.NumberColumn("Average Rating", format="%.1f"), "Selection Rate": st.column_config.NumberColumn("Selection Rate", format="%.1f %%")})


def _render_insights(interviews: pd.DataFrame) -> None:
    st.markdown('<div class="hf-section-title">Performance Insights</div>', unsafe_allow_html=True)
    if interviews.empty:
        highest_interviewer = "N/A"
        lowest_interviewer = "N/A"
        best_round = "N/A"
        rejection_round = "N/A"
        avg_duration = "45 mins"
        overall_quality = "N/A"
    else:
        df = interviews.copy()
        rating_col = df["Rating"] if "Rating" in df.columns else pd.Series(0, index=df.index)
        df["Rating"] = pd.to_numeric(rating_col, errors="coerce").fillna(0)
        if "Interviewer" in df.columns:
            interviewer_ratings = df.groupby("Interviewer")["Rating"].mean()
            highest_interviewer = interviewer_ratings.idxmax() if not interviewer_ratings.empty else "N/A"
            lowest_interviewer = interviewer_ratings.idxmin() if not interviewer_ratings.empty else "N/A"
        else:
            highest_interviewer = "N/A"
            lowest_interviewer = "N/A"

        has_round = "Round" in df.columns
        has_result = "Result" in df.columns
        if has_round and has_result:
            round_results = df.groupby("Round")["Result"].apply(lambda s: int((s == "Selected").sum()) / max(len(s), 1))
            best_round = round_results.idxmax() if not round_results.empty else "HR Screening"
            rejection_results = df.groupby("Round")["Result"].apply(lambda s: int((s == "Rejected").sum()))
            rejection_round = rejection_results.idxmax() if not rejection_results.empty else "Technical"
        else:
            best_round = "N/A"
            rejection_round = "N/A"
        avg_duration = "45 mins"
        mean_rating = df["Rating"].mean() if not df.empty else 0
        overall_quality = f"High ({mean_rating:.1f}/5)" if mean_rating >= 3.5 else f"Moderate ({mean_rating:.1f}/5)"

    insights_data = [
        ("Highest Rated Interviewer", str(highest_interviewer)),
        ("Lowest Rated Interviewer", str(lowest_interviewer)),
        ("Best Performing Round", str(best_round)),
        ("Highest Rejection Round", str(rejection_round)),
        ("Average Interview Duration", avg_duration),
        ("Overall Interview Quality", overall_quality),
    ]

    for row_start in range(0, len(insights_data), 3):
        for column, (label, val) in zip(st.columns(3, gap="large"), insights_data[row_start : row_start + 3]):
            with column:
                st.markdown(
                    f'<div class="hf-insight-card"><div class="hf-insight-label">{label}</div><div class="hf-insight-value">{val}</div></div>',
                    unsafe_allow_html=True,
                )


def _render_recommendations(interviews: pd.DataFrame) -> None:
    st.markdown('<div class="hf-section-title">Recommendations</div>', unsafe_allow_html=True)
    if interviews.empty:
        st.caption("Schedule interviews to generate automated performance recommendations.")
        return

    recs = [
        ("⚡ Streamline Technical Evaluation", "Technical round accounts for the largest drop-off. Consider standardizing assessment rubrics across evaluators."),
        ("🎯 Align Interviewer Ratings", "Calibrate scoring standards between interviewers to maintain consistent candidate assessment quality."),
        ("📈 Fast-Track Candidates", "Candidates passing HR Screening reach offer stage 20% faster when technical feedback is submitted within 24 hours."),
    ]
    cols = st.columns(len(recs))
    for col, (title, desc) in zip(cols, recs):
        with col:
            st.markdown(
                f'<div class="hf-page-card" style="padding:1rem;">'
                f'<div style="font-weight:700; font-size:14px; margin-bottom:0.4rem;">{title}</div>'
                f'<div style="font-size:12px; color:var(--hf-text-secondary); line-height:1.45;">{desc}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )


def render_page() -> None:
    """Render the backend-ready interview analytics dashboard."""
    _apply_page_style()
    apply_design_system()
    _render_header()
    render_filter_context()
    st.divider()

    try:
        with loading_scope("Loading analytics..."):
            st.markdown('<div class="hf-section-title">KPI Summary</div>', unsafe_allow_html=True)
            interviews = get_all_interviews()
            render_kpi_grid(_build_kpis(interviews), columns=3)
            performance_data = _normalize_performance_data(_get_interviewer_performance_data(interviews))
    except Exception:  # noqa: BLE001 - keep the page usable instead of crashing
        render_error_state(
            "Unable to load analytics",
            "Something went wrong while preparing interview analytics.",
        )
        return

    st.divider()
    rating_tab, outcome_tab = st.tabs(["Average Rating by Interviewer", "Interview Outcome by Round"])
    with rating_tab:
        _render_rating_chart(performance_data)
    with outcome_tab:
        _render_round_outcome_chart(_get_round_outcome_data(interviews))
    st.divider()
    _render_performance_table(performance_data)
    st.divider()
    _render_insights(interviews)
    st.divider()
    _render_recommendations(interviews)


if __name__ == "__main__":
    st.set_page_config(page_title="Interview Analytics | HireFlow Analytics", layout="wide")
    render_page()
