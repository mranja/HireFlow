"""Shared visual primitives aligned with the HireFlow Stitch reference."""

from __future__ import annotations

import streamlit as st


def apply_design_system() -> None:
    """Apply the light, data-first HireFlow application design system."""
    st.markdown(
        """
        <style>
        :root { --hf-blue: #2563eb; --hf-blue-deep: #0053db; --hf-canvas: #faf9ff; --hf-sidebar: #f2f3ff; --hf-card: #ffffff; --hf-ink: #172033; --hf-muted: #626779; --hf-line: #d9ddea; --hf-soft: #eef1ff; --hf-green: #168c52; --hf-amber: #b85a00; --hf-red: #c74141; }
        .stApp { background: var(--hf-canvas); color: var(--hf-ink); font-family: Inter, Arial, sans-serif; }
        .block-container { max-width: none !important; padding: 1.7rem 2.5rem 3rem !important; }
        [data-testid="stSidebar"] { background: var(--hf-sidebar); border-right: 1px solid var(--hf-line); }
        [data-testid="stSidebar"] > div:first-child { padding: 1.6rem 1rem 1.2rem; }
        [data-testid="stSidebarNav"] { display: none; }
        [data-testid="stSidebar"] * { color: #4e5568 !important; }
        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color: var(--hf-muted); }
        [data-testid="stSidebar"] h1 { color: #0053db; font-size: 1.3rem; letter-spacing: -.035em; }
        [data-testid="stSidebar"] hr { margin: 1.2rem 0 !important; border-color: #d4d8e7 !important; }
        [data-testid="stSidebar"] [role="radiogroup"] { gap: .2rem; }
        [data-testid="stSidebar"] [data-testid="stRadio"] label { border-radius: 9px; color: #4e5568; font-size: .98rem; font-weight: 550; min-height: 48px; padding: .6rem .85rem; transition: background .15s ease; }
        [data-testid="stSidebar"] [data-testid="stRadio"] label:hover { background: #e4e9ff; }
        [data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) { background: var(--hf-blue); color: #fff; box-shadow: 0 2px 5px rgba(37,99,235,.18); }
        [data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) * { color: #fff !important; }
        [data-testid="stSidebar"] [data-testid="stRadio"] [data-testid="stMarkdownContainer"] p { color: inherit !important; }
        [data-testid="stSidebar"] [data-testid="stRadio"] input { display: none; }
        [data-testid="stSidebar"] [data-testid="stRadio"] label > div:first-child { display: none; }
        [data-testid="stSidebar"] [data-baseweb="select"] > div, [data-testid="stSidebar"] [data-baseweb="input"] > div { background: #fff !important; border-color: #d7dce9 !important; }
        .hf-shell-topbar { align-items: center; border-bottom: 1px solid var(--hf-line); display: flex; gap: 1.25rem; margin: -1.7rem -2.5rem 1.8rem; min-height: 68px; padding: 0 2.5rem; background: rgba(255,255,255,.55); }
        .hf-shell-search { align-items: center; background: #f0f2ff; border-radius: 11px; color: #5d6373; display: flex; flex: 1; font-size: .95rem; max-width: 580px; padding: .62rem .9rem; }
        .hf-shell-actions { align-items: center; display: flex; gap: 1rem; margin-left: auto; color: #4a5266; }
        .hf-shell-icon { font-size: 1.18rem; line-height: 1; }
        .hf-shell-user { align-items: center; border-left: 1px solid var(--hf-line); display: flex; gap: .65rem; margin-left: .3rem; padding-left: 1.15rem; font-size: .9rem; font-weight: 700; }
        .hf-shell-avatar { align-items: center; background: #d9e5ff; border-radius: 50%; color: #1e4eaf; display: inline-flex; font-size: .74rem; font-weight: 750; height: 31px; justify-content: center; width: 31px; }
        .hf-page-title { color: var(--hf-ink) !important; font-size: 1.55rem !important; font-weight: 700 !important; letter-spacing: -.03em; margin-bottom: .3rem !important; }
        .hf-page-subtitle { color: var(--hf-muted) !important; font-size: .96rem !important; margin-bottom: 1.15rem !important; }
        .hf-breadcrumb { display: none; }
        .hf-section-title { color: var(--hf-ink) !important; font-size: 1.02rem !important; font-weight: 700 !important; margin-bottom: .8rem !important; }
        .hf-page-card, .hf-card, .hf-report-card, .hf-placeholder-card, .hf-small-card, .hf-insight-card, .hf-empty-state, .hf-table-placeholder, .hf-chart-placeholder, .hf-loading-state, .hf-error-state { background: var(--hf-card) !important; border: 1px solid var(--hf-line) !important; border-radius: 12px !important; box-shadow: 0 1px 3px rgba(15,23,42,.035), 0 1px 2px rgba(15,23,42,.02) !important; }
        .hf-empty-state, .hf-table-placeholder, .hf-chart-placeholder, .hf-loading-state { border-style: dashed !important; color: var(--hf-muted) !important; }
        .hf-placeholder-card { min-height: 210px !important; padding: 1.35rem !important; }
        .hf-card-title, .hf-report-title { color: var(--hf-ink) !important; font-weight: 700 !important; }
        .hf-card-text, .hf-report-description { color: var(--hf-muted) !important; }
        .hf-empty-state, .hf-loading-state, .hf-error-state { align-items: center; display: flex; flex-direction: column; justify-content: center; gap: .3rem; min-height: 140px; padding: 1.5rem 1.25rem; text-align: center; }
        .hf-empty-icon { font-size: 1.6rem; margin-bottom: .35rem; }
        .hf-empty-title, .hf-loading-text, .hf-error-title { color: var(--hf-ink) !important; font-size: .96rem !important; font-weight: 700 !important; }
        .hf-empty-description, .hf-error-description { color: var(--hf-muted) !important; font-size: .87rem !important; line-height: 1.55; max-width: 420px; }
        .hf-error-state { border-color: #f3c6c6 !important; background: #fff8f8 !important; }
        .hf-error-icon { align-items: center; background: #fdeaea; border-radius: 50%; color: var(--hf-red); display: inline-flex; font-size: 1.2rem; height: 38px; justify-content: center; margin-bottom: .3rem; width: 38px; }
        .hf-loading-spinner { animation: hf-spin 0.85s linear infinite; border: 3px solid var(--hf-soft); border-top-color: var(--hf-blue); border-radius: 50%; height: 26px; width: 26px; }
        @keyframes hf-spin { to { transform: rotate(360deg); } }
        div[data-testid="stMetric"] { background: var(--hf-card) !important; border: 1px solid var(--hf-line) !important; border-radius: 12px !important; box-shadow: 0 1px 3px rgba(15,23,42,.035); padding: 1rem 1.15rem !important; }
        [data-testid="stMetricLabel"] { color: var(--hf-muted) !important; font-size: .72rem !important; font-weight: 700 !important; letter-spacing: .055em; text-transform: uppercase; }
        [data-testid="stMetricValue"] { color: var(--hf-ink) !important; font-feature-settings: "tnum"; }
        .stButton > button, .stDownloadButton > button { background: #fff; border: 1px solid #cdd3e0; border-radius: 8px; color: #303849; font-weight: 650; min-height: 2.5rem; }
        .stButton > button[kind="primary"] { background: var(--hf-blue) !important; border-color: var(--hf-blue) !important; color: #fff !important; box-shadow: 0 2px 4px rgba(37,99,235,.18); }
        [data-baseweb="input"] > div, [data-baseweb="select"] > div { border-radius: 8px !important; border-color: #cfd5e3 !important; min-height: 42px; }
        [data-testid="stTextInput"] input, [data-testid="stTextInput"] input::placeholder, [data-baseweb="select"] *, [data-baseweb="input"] * { color: #303849 !important; }
        [data-testid="stTextInput"] [data-baseweb="input"] > div, [data-baseweb="select"] > div { background: #fff !important; }
        [data-baseweb="input"] > div:focus-within, [data-baseweb="select"] > div:focus-within { border-color: var(--hf-blue) !important; box-shadow: 0 0 0 3px rgba(37,99,235,.12) !important; }
        [data-testid="stDataFrame"] { border: 1px solid var(--hf-line); border-radius: 12px; overflow: hidden; }
        [data-testid="stDataFrame"] [role="grid"], [data-testid="stDataFrame"] canvas { background: #fff !important; }
        [data-baseweb="tab-list"] { gap: .6rem; border-bottom-color: var(--hf-line); }
        [data-baseweb="tab"] { font-weight: 650; padding-left: .7rem; padding-right: .7rem; }
        [data-testid="stExpander"] { border: 1px solid var(--hf-line); border-radius: 12px; background: #fff; }
        hr { border-color: var(--hf-line) !important; margin: 1.65rem 0 !important; }
        @media (max-width: 1100px) { .block-container { padding: 1.4rem 1.4rem 2.5rem !important; } div[data-testid="stMetric"] { padding: .85rem 1rem !important; } }
        @media (max-width: 900px) { .block-container { padding: 1.15rem 1rem 2rem !important; } .hf-shell-topbar { margin: -1.15rem -1rem 1.25rem; padding: 0 1rem; } .hf-shell-user { display: none; } .hf-shell-search { font-size: .82rem; } }
        @media (max-width: 640px) { .hf-page-title { font-size: 1.3rem !important; } .hf-page-subtitle { font-size: .88rem !important; } .hf-shell-search { display: none; } .hf-placeholder-card, .hf-empty-state, .hf-loading-state, .hf-error-state { min-height: 120px !important; padding: 1rem !important; } div[data-testid="stMetric"] { min-height: auto; } }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_topbar() -> None:
    """Render the compact utility bar shown above every workspace page."""
    st.markdown(
        """
        <div class="hf-shell-topbar">
            <div class="hf-shell-search">⌕&nbsp;&nbsp; Search candidates, jobs, or reports...</div>
            <div class="hf-shell-actions"><span class="hf-shell-icon">◔</span><span class="hf-shell-icon">♧</span><span class="hf-shell-icon">?</span>
                <span class="hf-shell-user"><span class="hf-shell-avatar">AR</span>Alex Rivera</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_page_header(title: str, description: str, section: str) -> None:
    """Render a page heading with visual alignment to the Stitch layouts."""
    st.markdown(f'<div class="hf-page-title">{title}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="hf-page-subtitle">{description}</div>', unsafe_allow_html=True)