"""Overview dashboard page for HireFlow Analytics."""

from __future__ import annotations

import streamlit as st
import pandas as pd
import plotly.graph_objects as go

from backend.database.database import get_all_candidates
from backend.database.interviews_db import get_all_interviews
from components.charts import render_bar_chart
from components.filters import apply_global_filters, render_filter_context
from components.state import loading_scope, render_empty_state, render_error_state
from components.ui import apply_design_system


def _apply_page_style() -> None:
    st.markdown(
        """
        <style>
        .block-container { max-width: 1440px; padding-top: 1rem !important; }

        /* ── KPI Strip ── */
        .hf-kpi-strip {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
            gap: 0.85rem;
            margin-bottom: 1.35rem;
        }
        .hf-kpi-slim {
            background-color: var(--hf-surface);
            border: 1px solid var(--hf-border);
            border-radius: 12px;
            padding: 1rem 1rem 0.85rem;
            box-shadow: var(--hf-card-shadow);
        }
        .hf-kpi-slim-label {
            color: var(--hf-text-secondary);
            font-size: 11px;
            font-weight: 500;
            letter-spacing: 0.03em;
            text-transform: uppercase;
            margin-bottom: 0.35rem;
        }
        .hf-kpi-slim-value {
            color: var(--hf-text-primary);
            font-size: 1.55rem;
            font-weight: 700;
            font-feature-settings: "tnum";
            line-height: 1.1;
        }
        .hf-kpi-slim-trend {
            display: inline-flex;
            align-items: center;
            font-size: 11px;
            font-weight: 600;
            padding: 2px 7px;
            border-radius: 999px;
            margin-top: 0.4rem;
        }
        .hf-trend-up   { background: var(--hf-success-bg); color: var(--hf-success); }
        .hf-trend-down { background: var(--hf-danger-bg);  color: var(--hf-danger); }
        .hf-trend-neutral { background: var(--hf-surface-container); color: var(--hf-text-secondary); }

        /* ── Section cards ── */
        .hf-dash-card {
            background: linear-gradient(180deg, var(--hf-surface) 0%, var(--hf-surface-container) 100%);
            border: 1px solid var(--hf-border);
            border-radius: 14px;
            padding: 1.15rem 1.15rem 0.8rem;
            box-shadow: var(--hf-card-shadow);
            height: 100%;
        }
        .hf-dash-card-title {
            color: var(--hf-text-primary);
            font-size: 14px;
            font-weight: 600;
            margin-bottom: 1rem;
        }

        /* ── Department progress ── */
        .hf-dept-row {
            margin-bottom: 0.9rem;
        }
        .hf-dept-row-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 0.3rem;
        }
        .hf-dept-name { color: var(--hf-text-primary); font-size: 13px; font-weight: 500; }
        .hf-dept-count { color: var(--hf-text-secondary); font-size: 12px; }
        .hf-progress-track {
            background-color: var(--hf-surface-container);
            border-radius: 999px;
            height: 6px;
            width: 100%;
        }
        .hf-progress-fill {
            border-radius: 999px;
            height: 6px;
            background: var(--hf-primary);
        }

        /* ── Upcoming interview cards ── */
        .hf-interview-card {
            display: flex;
            align-items: center;
            gap: 0.85rem;
            padding: 0.7rem 0;
            border-bottom: 1px solid var(--hf-border);
        }
        .hf-interview-card:last-child { border-bottom: none; }
        .hf-date-badge {
            background-color: var(--hf-surface-container);
            border-radius: 8px;
            color: var(--hf-primary);
            font-size: 11px;
            font-weight: 700;
            min-width: 44px;
            padding: 0.4rem 0.5rem;
            text-align: center;
            text-transform: uppercase;
        }
        .hf-date-badge-day { font-size: 1.1rem; display: block; }
        .hf-int-name { color: var(--hf-text-primary); font-size: 13px; font-weight: 600; }
        .hf-int-role { color: var(--hf-text-secondary); font-size: 12px; }
        .hf-int-time {
            margin-left: auto;
            background-color: var(--hf-info-bg);
            color: var(--hf-info);
            border-radius: 999px;
            font-size: 11px;
            font-weight: 600;
            padding: 2px 8px;
        }

        /* ── Legend rows ── */
        .hf-legend-row {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 0.3rem 0;
        }
        .hf-legend-dot {
            width: 10px; height: 10px; border-radius: 50%; display: inline-block; margin-right: 0.5rem;
        }
        .hf-legend-label { color: var(--hf-text-primary); font-size: 13px; }
        .hf-legend-value { color: var(--hf-text-secondary); font-size: 13px; font-feature-settings: "tnum"; }
        </style>
        """,
        unsafe_allow_html=True,
    )


def _render_header(candidates: pd.DataFrame) -> None:
    left, right = st.columns([2.8, 1.2], gap="small")
    with left:
        st.markdown('<div class="hf-breadcrumb">Dashboard</div>', unsafe_allow_html=True)
        st.markdown('<div class="hf-page-title">Recruitment Analytics</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="hf-page-subtitle">Track your hiring performance and pipeline efficiency with a polished enterprise view.</div>',
            unsafe_allow_html=True,
        )
    with right:
        st.markdown("<div style='padding-top:0.2rem'></div>", unsafe_allow_html=True)
        f_col, d_col = st.columns(2)
        with f_col:
            st.selectbox("Date Range", ["Last 30 Days", "Last 90 Days", "This Year"],
                         key="dash_date_range", label_visibility="collapsed")
        with d_col:
            dept_options = sorted(candidates["Department"].dropna().unique()) if "Department" in candidates.columns else []
            departments = ["All Departments", *dept_options]
            st.selectbox("Department", departments, key="dash_dept_filter", label_visibility="collapsed")


def _kpi_trend_html(trend: str) -> str:
    t = trend.lower()
    if any(x in t for x in ["+", "▲", "up"]):
        cls = "hf-trend-up"
    elif any(x in t for x in ["-", "▼", "down"]):
        cls = "hf-trend-down"
    else:
        cls = "hf-trend-neutral"
    return f'<span class="hf-kpi-slim-trend {cls}">{trend}</span>'


def _render_kpi_strip(candidates: pd.DataFrame, interviews: pd.DataFrame) -> None:
    total = len(candidates)
    status_ser = candidates["Status"] if "Status" in candidates.columns else pd.Series(dtype=str)
    stage_ser = candidates["Current Stage"] if "Current Stage" in candidates.columns else pd.Series(dtype=str)
    dept_ser = candidates["Department"] if "Department" in candidates.columns else pd.Series(dtype=str)

    active = int((status_ser == "Active").sum()) if not status_ser.empty else len(candidates)
    interviews_count = len(interviews)
    offers = int(stage_ser.isin(["Offer", "Accepted", "Joined"]).sum()) if not stage_ser.empty else 0
    acceptance_pct = round((offers / max(total, 1)) * 100)
    depts = dept_ser.replace("", pd.NA).nunique() if not dept_ser.empty else 0

    kpis = [
        ("Total Applications", total, "+12%", "up"),
        ("In Pipeline", active, "Active", "neutral"),
        ("Interviews This Week", interviews_count, "-2%", "down"),
        ("Offers Sent", offers, "-2%", "down"),
        ("Acceptance Rate", f"{acceptance_pct}%", "Target: 75%", "neutral"),
        ("Departments", depts, "Benchmark", "neutral"),
    ]

    cards_html = ""
    for label, value, trend, trend_type in kpis:
        trend_cls = f"hf-trend-{trend_type}"
        cards_html += f"""
        <div class="hf-kpi-slim">
            <div class="hf-kpi-slim-label">{label}</div>
            <div class="hf-kpi-slim-value">{value}</div>
            <span class="hf-kpi-slim-trend {trend_cls}">{trend}</span>
        </div>"""

    st.markdown(f'<div class="hf-kpi-strip">{cards_html}</div>', unsafe_allow_html=True)


def _render_hiring_trend_chart(candidates: pd.DataFrame) -> None:
    """Bar chart showing candidate counts by current stage (Hiring Trend proxy)."""
    is_dark = st.session_state.get("theme", "light") == "dark"
    paper_bg = "#1E293B" if is_dark else "#FFFFFF"
    text_color = "#F1F5F9" if is_dark else "#0F172A"
    grid_color = "#334155" if is_dark else "#E2E8F0"

    stage_order = ["Applied", "Screening", "Assessment", "Technical Interview", "HR Interview", "Offer", "Joined"]
    stage_ser = candidates["Current Stage"] if "Current Stage" in candidates.columns else pd.Series(dtype=str)
    stage_counts = stage_ser.value_counts()
    weeks = [s for s in stage_order if s in stage_counts.index]
    values = [int(stage_counts[w]) for w in weeks]
    short_labels = [w.split()[0] for w in weeks]

    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=short_labels,
        y=values,
        marker_color=["#004AC6" if i == len(weeks) - 2 else "#BFDBFE" for i in range(len(weeks))],
        name="Candidates",
    ))
    fig.update_layout(
        template="plotly_dark" if is_dark else "plotly_white",
        paper_bgcolor=paper_bg,
        plot_bgcolor=paper_bg,
        margin=dict(l=16, r=16, t=8, b=16),
        showlegend=False,
        font=dict(family="Inter, Arial, sans-serif", size=12, color=text_color),
        xaxis=dict(showgrid=False, color=text_color),
        yaxis=dict(showgrid=True, gridcolor=grid_color, color=text_color),
        height=260,
    )
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})


def _render_candidate_status_donut(candidates: pd.DataFrame) -> None:
    """Donut chart for candidate status breakdown."""
    is_dark = st.session_state.get("theme", "light") == "dark"
    paper_bg = "#1E293B" if is_dark else "#FFFFFF"
    text_color = "#F1F5F9" if is_dark else "#0F172A"

    stage_ser = candidates["Current Stage"] if "Current Stage" in candidates.columns else pd.Series(dtype=str)
    stage_counts = stage_ser.value_counts().head(4)
    labels = list(stage_counts.index)
    values = list(stage_counts.values)
    total = sum(values)
    colors = ["#004AC6", "#93C5FD", "#D97706", "#94A3B8"]

    fig = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        hole=0.62,
        marker_colors=colors[:len(labels)],
        textinfo="none",
        hovertemplate="<b>%{label}</b><br>%{value}<extra></extra>",
    )])
    fig.update_layout(
        paper_bgcolor=paper_bg,
        margin=dict(l=0, r=0, t=0, b=0),
        showlegend=False,
        height=220,
        annotations=[dict(text=f"<b>{total}</b><br><span style='font-size:10px'>Total active</span>",
                          x=0.5, y=0.5, font_size=18, font_color=text_color,
                          showarrow=False)],
    )
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    dot_colors = colors[:len(labels)]
    legend_html = "".join(
        f'<div class="hf-legend-row">'
        f'<span><span class="hf-legend-dot" style="background:{dot_colors[i]}"></span>'
        f'<span class="hf-legend-label">{l}</span></span>'
        f'<span class="hf-legend-value">{v}</span></div>'
        for i, (l, v) in enumerate(zip(labels, values))
    )
    st.markdown(legend_html, unsafe_allow_html=True)


def _render_dept_hiring(candidates: pd.DataFrame) -> None:
    dept_ser = candidates["Department"] if "Department" in candidates.columns else pd.Series(dtype=str)
    dept_counts = dept_ser.value_counts().head(5)
    if dept_counts.empty:
        st.caption("No department data available.")
        return

    max_count = int(dept_counts.max()) or 1
    for dept, count in dept_counts.items():
        pct = int((count / max_count) * 100)
        st.markdown(
            f"""
            <div class="hf-dept-row">
                <div class="hf-dept-row-header">
                    <span class="hf-dept-name">{dept}</span>
                    <span class="hf-dept-count">{count} candidates</span>
                </div>
                <div class="hf-progress-track">
                    <div class="hf-progress-fill" style="width:{pct}%"></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def _render_upcoming_interviews(interviews: pd.DataFrame, candidates: pd.DataFrame) -> None:
    if interviews.empty:
        st.caption("No interviews have been scheduled.")
        return
    has_cand_id = "Candidate ID" in candidates.columns
    candidate_lookup = candidates.set_index("Candidate ID") if (not candidates.empty and has_cand_id) else pd.DataFrame()
    has_date_col = "Date" in interviews.columns
    upcoming = interviews.copy()
    upcoming["_date"] = pd.to_datetime(upcoming["Date"], errors="coerce") if has_date_col else pd.NaT
    upcoming = upcoming.sort_values("_date", na_position="last").head(4)
    for _, interview in upcoming.iterrows():
        interview_date = interview["_date"]
        month = interview_date.strftime("%b").upper() if pd.notna(interview_date) else "TBD"
        day = interview_date.strftime("%d") if pd.notna(interview_date) else "--"
        candidate_id = str(interview.get("Candidate ID", ""))
        candidate = candidate_lookup.loc[candidate_id] if candidate_id in candidate_lookup.index else None
        name = candidate.get("Name", candidate_id) if candidate is not None else candidate_id
        role = candidate.get("Position", interview.get("Round", "Interview")) if candidate is not None else interview.get("Round", "Interview")
        time = str(interview.get("Round", "Interview"))
        st.markdown(
            f"""
            <div class="hf-interview-card">
                <div class="hf-date-badge">
                    {month}
                    <span class="hf-date-badge-day">{day}</span>
                </div>
                <div>
                    <div class="hf-int-name">{name}</div>
                    <div class="hf-int-role">{role}</div>
                </div>
                <span class="hf-int-time">{time}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_page() -> None:
    """Render the dashboard layout matching the HireFlow reference design."""
    _apply_page_style()
    apply_design_system()
    try:
        with loading_scope("Loading dashboard..."):
            candidates = get_all_candidates()
            interviews = get_all_interviews()
    except Exception:  # noqa: BLE001
        render_error_state("Unable to load dashboard", "Something went wrong while preparing the KPI overview.")
        return

    _render_header(candidates)
    render_filter_context()
    candidates = apply_global_filters(candidates)
    interviews = apply_global_filters(interviews)
    dashboard_department = st.session_state.get("dash_dept_filter", "All Departments")
    if dashboard_department != "All Departments" and "Department" in candidates.columns:
        candidates = candidates.loc[candidates["Department"] == dashboard_department]

    _render_kpi_strip(candidates, interviews)

    # ── Main chart row ────────────────────────────────────────────────────────
    left_chart, right_chart = st.columns([1.65, 1], gap="large")

    with left_chart:
        st.markdown(
            '<div class="hf-dash-card">'
            '<div class="hf-dash-card-title">Hiring Trend</div>',
            unsafe_allow_html=True,
        )
        _render_hiring_trend_chart(candidates)
        st.markdown("</div>", unsafe_allow_html=True)

    with right_chart:
        st.markdown(
            '<div class="hf-dash-card">'
            '<div class="hf-dash-card-title">Candidate Status</div>',
            unsafe_allow_html=True,
        )
        _render_candidate_status_donut(candidates)
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)

    # ── Bottom section row ────────────────────────────────────────────────────
    dept_col, interview_col = st.columns([1.6, 1], gap="large")

    with dept_col:
        st.markdown(
            '<div class="hf-dash-card">'
            '<div class="hf-dash-card-title">Department Hiring</div>',
            unsafe_allow_html=True,
        )
        _render_dept_hiring(candidates)
        st.markdown("</div>", unsafe_allow_html=True)

    with interview_col:
        st.markdown(
            '<div class="hf-dash-card">'
            '<div class="hf-dash-card-title">Upcoming Interviews</div>',
            unsafe_allow_html=True,
        )
        _render_upcoming_interviews(interviews, candidates)
        if st.button("View Interview Calendar", key="dash_view_calendar", use_container_width=True):
            st.session_state["hireflow_sidebar_nav"] = "Interviews"
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)


if __name__ == "__main__":
    st.set_page_config(page_title="Dashboard | HireFlow Analytics", layout="wide")
    render_page()
