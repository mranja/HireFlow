"""Shared visual primitives aligned with the HireFlow design system."""

from __future__ import annotations

from html import escape
import streamlit as st


def render_status_chip(status: str) -> str:
    """Return an HTML snippet for a pill-shaped status chip matching HireFlow design tokens."""
    val = str(status or "").strip()
    s = val.lower()
    if s in {"active", "active pipeline", "hired", "joined", "pass", "accepted", "completed", "success"}:
        chip_cls = "hf-chip-success"
    elif s in {"on hold", "hold", "paused", "pending", "pending feedback", "scheduled", "in progress"}:
        chip_cls = "hf-chip-warning"
    elif s in {"rejected", "reject", "cancelled", "inactive", "failed"}:
        chip_cls = "hf-chip-danger"
    else:
        chip_cls = "hf-chip-info"
    return f'<span class="hf-status-chip {chip_cls}">{escape(val)}</span>'


def apply_design_system() -> None:
    """Apply the central HireFlow application design system (Light / Dark theme aware)."""
    theme = st.session_state.get("theme", "light")
    is_dark = theme == "dark"

    if is_dark:
        theme_vars = """
        :root {
            --hf-primary: #2563EB;
            --hf-primary-hover: #1D4ED8;
            --hf-bg: #0F172A;
            --hf-surface: #1E293B;
            --hf-surface-container: #334155;
            --hf-border: #334155;
            --hf-text-primary: #F1F5F9;
            --hf-text-secondary: #94A3B8;
            --hf-sidebar-bg: #111827;
            --hf-sidebar-border: #1E293B;
            --hf-sidebar-active-bg: rgba(37, 99, 235, 0.20);
            --hf-sidebar-active-text: #60A5FA;
            --hf-success: #4ADE80;
            --hf-success-bg: rgba(22, 163, 74, 0.22);
            --hf-warning: #FBBF24;
            --hf-warning-bg: rgba(217, 119, 6, 0.22);
            --hf-danger: #F87171;
            --hf-danger-bg: rgba(220, 38, 38, 0.22);
            --hf-info: #60A5FA;
            --hf-info-bg: rgba(29, 78, 216, 0.22);
            --hf-input-bg: #1E293B;
            --hf-card-shadow: 0 1px 3px rgba(0, 0, 0, 0.3);
        }
        """
    else:
        theme_vars = """
        :root {
            --hf-primary: #2563EB;
            --hf-primary-hover: #1D4ED8;
            --hf-bg: #F8FAFC;
            --hf-surface: #FFFFFF;
            --hf-surface-container: #F1F5F9;
            --hf-border: #E2E8F0;
            --hf-text-primary: #0F172A;
            --hf-text-secondary: #475569;
            --hf-sidebar-bg: #FFFFFF;
            --hf-sidebar-border: #E2E8F0;
            --hf-sidebar-active-bg: #EFF6FF;
            --hf-sidebar-active-text: #2563EB;
            --hf-success: #16A34A;
            --hf-success-bg: #DCFCE7;
            --hf-warning: #D97706;
            --hf-warning-bg: #FEF3C7;
            --hf-danger: #DC2626;
            --hf-danger-bg: #FEE2E2;
            --hf-info: #1D4ED8;
            --hf-info-bg: #DBEAFE;
            --hf-input-bg: #FFFFFF;
            --hf-card-shadow: 0 1px 3px rgba(15, 23, 42, 0.03);
        }
        """

    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
        {theme_vars}

        html, body, [class*="css"], .stApp, * {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
            box-sizing: border-box;
        }}

        .stApp {{
            background-color: var(--hf-bg) !important;
            color: var(--hf-text-primary) !important;
        }}

        header[data-testid="stHeader"], [data-testid="stHeader"], [data-testid="stAppHeader"], .stAppHeader {{
            height: 0 !important;
            min-height: 0 !important;
            background: transparent !important;
        }}

        [data-testid="stSidebarCollapseButton"], [data-testid="stSidebarCollapsedControl"] {{
            display: none !important;
        }}

        [data-testid="stAppViewContainer"] {{
            margin-top: 0 !important;
        }}

        .block-container, [data-testid="stMainBlockContainer"] {{
            max-width: 1440px !important;
            padding: 0 2rem 3rem !important;
        }}

        /* ── Sidebar Styling ── */
        section[data-testid="stSidebar"] {{
            background-color: var(--hf-sidebar-bg) !important;
            border-right: 1px solid var(--hf-sidebar-border) !important;
        }}

        section[data-testid="stSidebar"] > div:first-child {{
            padding: 1.25rem 1rem 1.5rem !important;
        }}

        section[data-testid="stSidebarContent"] {{
            padding-top: 1rem !important;
        }}

        section[data-testid="stSidebarHeader"] {{
            height: 0 !important;
            min-height: 0 !important;
            padding: 0 !important;
        }}

        section[data-testid="stSidebarNav"] {{
            display: none !important;
        }}

        section[data-testid="stSidebar"] * {{
            color: var(--hf-text-secondary) !important;
        }}

        .hf-brand {{
            align-items: center;
            display: flex;
            gap: 0.75rem;
            margin: 0.25rem 0.5rem 1.25rem;
        }}

        .hf-brand-mark {{
            align-items: center;
            background: var(--hf-primary);
            border-radius: 10px;
            color: #ffffff !important;
            display: inline-flex;
            font-size: 0.85rem;
            font-weight: 700;
            height: 38px;
            justify-content: center;
            letter-spacing: -0.02em;
            width: 38px;
        }}

        .hf-brand strong {{
            color: var(--hf-text-primary) !important;
            display: block;
            font-size: 1.25rem;
            font-weight: 700;
            letter-spacing: -0.02em;
            line-height: 1.1;
        }}

        .hf-brand small {{
            color: var(--hf-text-secondary) !important;
            display: block;
            font-size: 0.75rem;
            margin-top: 0.15rem;
        }}

        section[data-testid="stSidebar"] hr {{
            margin: 1rem 0 !important;
            border-color: var(--hf-border) !important;
        }}

        section[data-testid="stSidebar"] [role="radiogroup"] {{
            gap: 0.25rem;
        }}

        section[data-testid="stSidebar"] [data-testid="stRadio"] label {{
            border-radius: 8px !important;
            color: var(--hf-text-secondary) !important;
            font-size: 0.92rem !important;
            font-weight: 500 !important;
            min-height: 42px !important;
            padding: 0.6rem 0.85rem !important;
            transition: all 0.15s ease !important;
            width: 100% !important;
        }}

        section[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {{
            background-color: var(--hf-surface-container) !important;
            color: var(--hf-text-primary) !important;
        }}

        section[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {{
            background-color: var(--hf-sidebar-active-bg) !important;
            color: var(--hf-sidebar-active-text) !important;
            font-weight: 600 !important;
        }}

        section[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) * {{
            color: var(--hf-sidebar-active-text) !important;
        }}

        section[data-testid="stSidebar"] [data-testid="stRadio"] input {{
            display: none !important;
        }}

        section[data-testid="stSidebar"] [data-testid="stRadio"] label > div:first-child {{
            display: none !important;
        }}

        /* ── Topbar Styling ── */
        .hf-shell-topbar {{
            align-items: center;
            border: 1px solid var(--hf-border);
            border-radius: 14px;
            display: flex;
            gap: 1.25rem;
            margin: 0 -2rem 1.5rem;
            min-height: 64px;
            padding: 0 1.2rem;
            position: relative;
            z-index: 2;
            background: linear-gradient(135deg, var(--hf-surface) 0%, var(--hf-surface-container) 100%);
            box-shadow: var(--hf-card-shadow);
        }}

        .hf-shell-search {{
            align-items: center;
            background-color: var(--hf-surface);
            border: 1px solid var(--hf-border);
            border-radius: 999px;
            color: var(--hf-text-secondary);
            display: flex;
            flex: 1;
            font-size: 0.88rem;
            max-width: 520px;
            padding: 0.55rem 0.85rem;
        }}

        .hf-shell-actions {{
            align-items: center;
            display: flex;
            gap: 1rem;
            margin-left: auto;
            color: var(--hf-text-secondary);
        }}

        .hf-shell-icon {{
            font-size: 1.15rem;
            line-height: 1;
            cursor: pointer;
            color: var(--hf-text-secondary);
        }}

        .hf-shell-user {{
            align-items: center;
            border-left: 1px solid var(--hf-border);
            display: flex;
            gap: 0.65rem;
            margin-left: 0.3rem;
            padding-left: 1.15rem;
            font-size: 0.88rem;
            font-weight: 600;
            color: var(--hf-text-primary);
        }}

        .hf-sidebar-cta {{
            background: linear-gradient(135deg, var(--hf-primary) 0%, var(--hf-primary-hover) 100%);
            border-radius: 12px;
            color: white !important;
            margin: 0.25rem 0 0.9rem;
            padding: 0.8rem 0.95rem;
            box-shadow: 0 10px 24px rgba(37, 99, 235, 0.18);
        }}

        .hf-shell-avatar {{
            align-items: center;
            background-color: var(--hf-info-bg);
            border-radius: 50%;
            color: var(--hf-primary);
            display: inline-flex;
            font-size: 0.75rem;
            font-weight: 700;
            height: 32px;
            justify-content: center;
            width: 32px;
        }}

        /* ── Typography System ── */
        .hf-page-title, h1 {{
            color: var(--hf-text-primary) !important;
            font-size: 24px !important;
            font-weight: 700 !important;
            letter-spacing: -0.01em !important;
            line-height: 1.2 !important;
            margin-bottom: 4px !important;
        }}

        .hf-page-subtitle {{
            color: var(--hf-text-secondary) !important;
            font-size: 14px !important;
            font-weight: 400 !important;
            line-height: 1.5 !important;
            margin-bottom: 20px !important;
        }}

        .hf-breadcrumb {{
            color: var(--hf-text-secondary) !important;
            font-size: 12px !important;
            font-weight: 500 !important;
            margin-bottom: 4px !important;
        }}

        .hf-loading-state, .hf-empty-state, .hf-error-state {{
            background-color: var(--hf-surface) !important;
            border: 1px solid var(--hf-border) !important;
            border-radius: 12px !important;
            box-shadow: var(--hf-card-shadow) !important;
            padding: 1.1rem 1.15rem !important;
            min-height: 140px !important;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: flex-start;
            gap: 0.45rem;
        }}

        .hf-loading-spinner {{
            width: 26px;
            height: 26px;
            border: 3px solid var(--hf-border);
            border-top-color: var(--hf-primary);
            border-radius: 50%;
            animation: spin 0.9s linear infinite;
        }}

        .hf-loading-text, .hf-empty-title, .hf-error-title {{
            color: var(--hf-text-primary) !important;
            font-size: 0.95rem !important;
            font-weight: 600 !important;
        }}

        .hf-empty-description, .hf-error-description {{
            color: var(--hf-text-secondary) !important;
            font-size: 0.9rem !important;
            line-height: 1.45 !important;
        }}

        .hf-empty-icon, .hf-error-icon {{
            font-size: 1.2rem;
            margin-bottom: 0.1rem;
        }}

        @keyframes spin {{
            from {{ transform: rotate(0deg); }}
            to {{ transform: rotate(360deg); }}
        }}

        @media (max-width: 900px) {{
            .hf-shell-topbar {{
                flex-wrap: wrap;
                gap: 0.8rem;
                margin: 0 -1rem 1.25rem;
                padding: 0 1rem;
            }}
            .hf-shell-actions {{
                margin-left: 0;
                width: 100%;
                justify-content: flex-end;
            }}
        }}

        .hf-section-title, h2, h3 {{
            color: var(--hf-text-primary) !important;
            font-size: 20px !important;
            font-weight: 600 !important;
            margin-top: 16px !important;
            margin-bottom: 12px !important;
        }}

        .hf-field-label, .hf-card-label, .hf-detail-label, [data-testid="stMetricLabel"] {{
            color: var(--hf-text-secondary) !important;
            font-size: 12px !important;
            font-weight: 500 !important;
            letter-spacing: 0.01em !important;
            text-transform: uppercase !important;
        }}

        [data-testid="stMetricValue"], .hf-kpi-value, .hf-card-value {{
            color: var(--hf-text-primary) !important;
            font-feature-settings: "tnum" !important;
            font-variant-numeric: tabular-nums !important;
            font-weight: 700 !important;
        }}

        /* ── Cards & Container Surfaces (12px radius, 1px border, soft shadow) ── */
        .hf-page-card, .hf-card, .hf-report-card, .hf-placeholder-card, .hf-small-card, 
        .hf-insight-card, .hf-empty-state, .hf-table-placeholder, .hf-chart-placeholder, 
        .hf-loading-state, .hf-error-state, .hf-field-card {{
            background-color: var(--hf-surface) !important;
            border: 1px solid var(--hf-border) !important;
            border-radius: 12px !important;
            box-shadow: var(--hf-card-shadow) !important;
            color: var(--hf-text-primary) !important;
        }}

        div[data-testid="stExpander"], div[data-testid="stForm"], div[data-testid="stContainer"][data-border="true"] {{
            background-color: var(--hf-surface) !important;
            border: 1px solid var(--hf-border) !important;
            border-radius: 12px !important;
            box-shadow: var(--hf-card-shadow) !important;
        }}

        /* ── Status Chips (Pill-shaped 999px) ── */
        .hf-status-chip, .hf-chip {{
            display: inline-flex;
            align-items: center;
            padding: 3px 10px;
            border-radius: 999px !important;
            font-size: 12px;
            font-weight: 600;
            line-height: 1.2;
            letter-spacing: 0;
            text-transform: capitalize;
        }}

        .hf-chip-success, .hf-chip-green {{
            background-color: var(--hf-success-bg) !important;
            color: var(--hf-success) !important;
        }}

        .hf-chip-warning, .hf-chip-amber {{
            background-color: var(--hf-warning-bg) !important;
            color: var(--hf-warning) !important;
        }}

        .hf-chip-danger, .hf-chip-red {{
            background-color: var(--hf-danger-bg) !important;
            color: var(--hf-danger) !important;
        }}

        .hf-chip-info, .hf-chip-blue {{
            background-color: var(--hf-info-bg) !important;
            color: var(--hf-info) !important;
        }}

        /* ── Metric Cards ── */
        div[data-testid="stMetric"] {{
            background-color: var(--hf-surface) !important;
            border: 1px solid var(--hf-border) !important;
            border-radius: 12px !important;
            box-shadow: var(--hf-card-shadow) !important;
            padding: 1rem 1.15rem !important;
        }}

        /* ── Buttons (8px radius) ── */
        div[data-testid="stButton"] > button, 
        div[data-testid="stDownloadButton"] > button,
        div[data-testid="stFormSubmitButton"] > button {{
            border-radius: 8px !important;
            font-size: 14px !important;
            font-weight: 500 !important;
            min-height: 40px !important;
            transition: all 0.15s ease !important;
        }}

        div[data-testid="stButton"] > button[kind="primary"],
        div[data-testid="stFormSubmitButton"] > button[kind="primary"] {{
            background-color: var(--hf-primary) !important;
            border: 1px solid var(--hf-primary) !important;
            color: #ffffff !important;
            font-weight: 600 !important;
        }}

        div[data-testid="stButton"] > button[kind="primary"]:hover,
        div[data-testid="stFormSubmitButton"] > button[kind="primary"]:hover {{
            background-color: var(--hf-primary-hover) !important;
            border-color: var(--hf-primary-hover) !important;
        }}

        div[data-testid="stButton"] > button:not([kind="primary"]),
        div[data-testid="stFormSubmitButton"] > button:not([kind="primary"]) {{
            background-color: var(--hf-surface) !important;
            border: 1px solid var(--hf-border) !important;
            color: var(--hf-text-primary) !important;
        }}

        div[data-testid="stButton"] > button:not([kind="primary"]):hover,
        div[data-testid="stFormSubmitButton"] > button:not([kind="primary"]):hover {{
            background-color: var(--hf-surface-container) !important;
            border-color: var(--hf-border) !important;
        }}

        /* ── Inputs & Selects & Textareas (8px radius) ── */
        [data-baseweb="input"] > div, 
        [data-baseweb="select"] > div,
        [data-baseweb="textarea"] > div {{
            background-color: var(--hf-input-bg) !important;
            border: 1px solid var(--hf-border) !important;
            border-radius: 8px !important;
            min-height: 40px !important;
        }}

        [data-baseweb="input"] input, 
        [data-baseweb="select"] *,
        [data-baseweb="textarea"] textarea {{
            color: var(--hf-text-primary) !important;
        }}

        [data-baseweb="input"] > div:focus-within, 
        [data-baseweb="select"] > div:focus-within,
        [data-baseweb="textarea"] > div:focus-within {{
            border-color: var(--hf-primary) !important;
            box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.15) !important;
        }}

        /* ── Dataframes & Tables ── */
        [data-testid="stDataFrame"] {{
            border: 1px solid var(--hf-border) !important;
            border-radius: 12px !important;
            overflow: hidden !important;
            background-color: var(--hf-surface) !important;
        }}

        /* Table header row styling */
        [data-testid="stDataFrame"] th, div[role="columnheader"] {{
            background-color: var(--hf-surface-container) !important;
            color: var(--hf-text-secondary) !important;
            font-size: 12px !important;
            font-weight: 500 !important;
            letter-spacing: 0.01em !important;
            text-transform: uppercase !important;
            border-bottom: 1px solid var(--hf-border) !important;
        }}

        /* ── Tabs ── */
        [data-baseweb="tab-list"] {{
            gap: 0.5rem;
            border-bottom: 1px solid var(--hf-border) !important;
        }}

        [data-baseweb="tab"] {{
            font-weight: 500 !important;
            font-size: 14px !important;
            color: var(--hf-text-secondary) !important;
            padding: 0.6rem 0.85rem !important;
        }}

        [data-baseweb="tab"][aria-selected="true"] {{
            color: var(--hf-primary) !important;
            font-weight: 600 !important;
        }}

        hr {{
            border-color: var(--hf-border) !important;
            margin: 1.5rem 0 !important;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_topbar() -> None:
    """Render the compact utility bar shown above every workspace page."""
    current_theme = st.session_state.get("theme", "light")
    st.markdown(
        """
        <div class="hf-shell-topbar">
            <div class="hf-shell-search">⌕&nbsp;&nbsp; Search candidates, jobs, or reports...</div>
            <div class="hf-shell-actions">
                <span class="hf-shell-icon" title="Notifications">🔔</span>
                <span class="hf-shell-user">
                    <span class="hf-shell-avatar">AR</span>Alex Rivera
                </span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_page_header(title: str, description: str, section: str = "") -> None:
    """Render a page heading matching HireFlow design standards (24px bold title + gray subtitle)."""
    if section:
        st.markdown(f'<div class="hf-breadcrumb">Dashboard &gt; {section}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="hf-page-title">{title}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="hf-page-subtitle">{description}</div>', unsafe_allow_html=True)
