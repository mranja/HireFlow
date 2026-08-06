"""Shared visual primitives aligned with the HireFlow design system."""

from __future__ import annotations

from html import escape
import streamlit as st

from components.icons import get_icon


def render_status_chip(status: str) -> str:
    """Return an HTML snippet for a pill-shaped status chip matching HireFlow design tokens."""
    val = str(status or "").strip()
    s = val.lower()
    if s in {"active", "active pipeline", "hired", "joined", "pass", "accepted", "completed", "success"}:
        chip_cls = "hf-chip-success"
        icon_svg = get_icon("check", size=12, color="var(--hf-success)")
    elif s in {"on hold", "hold", "paused", "pending", "pending feedback", "scheduled", "in progress"}:
        chip_cls = "hf-chip-warning"
        icon_svg = get_icon("clock", size=12, color="var(--hf-warning)")
    elif s in {"rejected", "reject", "cancelled", "inactive", "failed"}:
        chip_cls = "hf-chip-danger"
        icon_svg = get_icon("x", size=12, color="var(--hf-danger)")
    else:
        chip_cls = "hf-chip-info"
        icon_svg = get_icon("info", size=12, color="var(--hf-info)")
    return f'<span class="hf-status-chip {chip_cls}">{icon_svg}&nbsp;{escape(val)}</span>'


def apply_design_system() -> None:
    """Apply the central HireFlow application design system (Light / Dark theme aware)."""
    theme = st.session_state.get("theme", "light")
    is_dark = theme == "dark"

    if is_dark:
        theme_vars = """
        :root {
            --hf-primary: #3b82f6;
            --hf-primary-hover: #2563eb;
            --hf-bg: #0b0f19;
            --hf-surface: #111827;
            --hf-surface-container: #1f2937;
            --hf-border: rgba(255, 255, 255, 0.12);
            --hf-text-primary: #f9fafb;
            --hf-text-secondary: #9ca3af;
            --hf-sidebar-bg: #0e131f;
            --hf-sidebar-border: rgba(255, 255, 255, 0.08);
            --hf-sidebar-active-bg: rgba(59, 130, 246, 0.22);
            --hf-sidebar-active-text: #60a5fa;
            --hf-success: #34d399;
            --hf-success-bg: rgba(16, 185, 129, 0.18);
            --hf-warning: #fbbf24;
            --hf-warning-bg: rgba(245, 158, 11, 0.18);
            --hf-danger: #f87171;
            --hf-danger-bg: rgba(239, 68, 68, 0.18);
            --hf-info: #60a5fa;
            --hf-info-bg: rgba(59, 130, 246, 0.18);
            --hf-input-bg: #1f2937;
            --hf-card-shadow: 0 4px 20px -2px rgba(0, 0, 0, 0.5);
        }
        """
    else:
        theme_vars = """
        :root {
            --hf-primary: #004ac6;
            --hf-primary-hover: #003ea8;
            --hf-secondary: #505f76;
            --hf-tertiary: #943700;
            --hf-bg: #faf8ff;
            --hf-surface: #ffffff;
            --hf-surface-container: #eaedff;
            --hf-surface-container-low: #f2f3ff;
            --hf-border: #c3c6d7;
            --hf-text-primary: #131b2e;
            --hf-text-secondary: #434655;
            --hf-sidebar-bg: #ffffff;
            --hf-sidebar-border: #c3c6d7;
            --hf-sidebar-active-bg: #eaedff;
            --hf-sidebar-active-text: #004ac6;
            --hf-success: #16a34a;
            --hf-success-bg: #dcfce7;
            --hf-warning: #d97706;
            --hf-warning-bg: #fef3c7;
            --hf-danger: #ba1a1a;
            --hf-danger-bg: #ffdad6;
            --hf-info: #004ac6;
            --hf-info-bg: #dbe1ff;
            --hf-input-bg: #ffffff;
            --hf-card-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.02), 0 1px 2px -1px rgba(0, 0, 0, 0.02);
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
            max-width: 1600px !important;
            padding: 1.5rem 2.5rem 3.5rem !important;
        }}

        /* ── Sidebar Styling ── */
        section[data-testid="stSidebar"] {{
            background-color: var(--hf-sidebar-bg) !important;
            border-right: 1px solid var(--hf-sidebar-border) !important;
            min-width: 17.5rem !important;
            width: 17.5rem !important;
        }}

        section[data-testid="stSidebar"] > div:first-child {{
            padding: 1.5rem 1rem 1.5rem !important;
        }}

        section[data-testid="stSidebarContent"] {{
            padding-top: 0.5rem !important;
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
            background: linear-gradient(135deg, var(--hf-primary) 0%, var(--hf-primary-hover) 100%);
            border-radius: 10px;
            color: #ffffff !important;
            display: inline-flex;
            font-size: 0.88rem;
            font-weight: 800;
            height: 40px;
            justify-content: center;
            letter-spacing: -0.02em;
            width: 40px;
            box-shadow: 0 4px 12px rgba(37, 99, 235, 0.3);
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
            gap: 0.35rem;
        }}

        section[data-testid="stSidebar"] [data-testid="stRadio"] label {{
            border-radius: 10px !important;
            color: var(--hf-text-secondary) !important;
            font-size: 0.92rem !important;
            font-weight: 500 !important;
            min-height: 42px !important;
            padding: 0.6rem 0.85rem !important;
            transition: all 0.2s ease !important;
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
            margin: -1.5rem -2.5rem 2rem;
            min-height: 64px;
            padding: 0 2.5rem;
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
            gap: 0.65rem;
            flex: 1;
            font-size: 0.88rem;
            max-width: 580px;
            padding: 0.55rem 1rem;
        }}

        .hf-shell-actions {{
            align-items: center;
            display: flex;
            gap: 1.15rem;
            margin-left: auto;
            color: var(--hf-text-secondary);
        }}

        .hf-shell-icon-btn {{
            align-items: center;
            justify-content: center;
            background: var(--hf-surface);
            border: 1px solid var(--hf-border);
            border-radius: 50%;
            width: 36px;
            height: 36px;
            display: inline-flex;
            cursor: pointer;
            color: var(--hf-text-secondary);
            transition: all 0.15s ease;
        }}

        .hf-shell-icon-btn:hover {{
            background: var(--hf-surface-container);
            color: var(--hf-text-primary);
        }}

        .hf-shell-user {{
            align-items: center;
            border-left: 1px solid var(--hf-border);
            display: flex;
            gap: 0.75rem;
            margin-left: 0.3rem;
            padding-left: 1.15rem;
            font-size: 0.88rem;
            font-weight: 600;
            color: var(--hf-text-primary);
        }}

        .hf-shell-avatar {{
            align-items: center;
            background: linear-gradient(135deg, var(--hf-primary) 0%, var(--hf-primary-hover) 100%);
            border-radius: 50%;
            color: white !important;
            display: inline-flex;
            font-size: 0.75rem;
            font-weight: 700;
            height: 34px;
            justify-content: center;
            width: 34px;
            box-shadow: 0 2px 8px rgba(37, 99, 235, 0.25);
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
            padding: 1.25rem 1.35rem !important;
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
            display: inline-flex;
            align-items: center;
            justify-content: center;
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

        /* ── Cards & Containers ── */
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

        /* ── Status Chips ── */
        .hf-status-chip, .hf-chip {{
            display: inline-flex;
            align-items: center;
            padding: 3px 10px;
            border-radius: 999px !important;
            font-size: 12px;
            font-weight: 600;
            line-height: 1.2;
            letter-spacing: 0;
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

        /* ── Buttons ── */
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
            background: linear-gradient(135deg, var(--hf-primary) 0%, var(--hf-primary-hover) 100%) !important;
            border: 1px solid var(--hf-primary) !important;
            color: #ffffff !important;
            font-weight: 600 !important;
            box-shadow: 0 4px 12px rgba(37, 99, 235, 0.2) !important;
        }}

        div[data-testid="stButton"] > button[kind="primary"]:hover,
        div[data-testid="stFormSubmitButton"] > button[kind="primary"]:hover {{
            box-shadow: 0 6px 16px rgba(37, 99, 235, 0.3) !important;
        }}

        div[data-testid="stButton"] > button:not([kind="primary"]),
        div[data-testid="stFormSubmitButton"] > button:not([kind="primary"]) {{
            background-color: var(--hf-surface) !important;
            border: 1px solid var(--hf-border) !important;
            color: var(--hf-text-primary) !important;
        }}

        /* ── Inputs ── */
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

        /* ── Input Focus States ── */
        [data-baseweb="input"] > div:focus-within,
        [data-baseweb="select"] > div:focus-within,
        [data-baseweb="textarea"] > div:focus-within {{
            border-color: var(--hf-primary) !important;
            box-shadow: 0 0 0 3px rgba(0, 74, 198, 0.1) !important;
            outline: none !important;
        }}

        /* ── Dataframes ── */
        [data-testid="stDataFrame"] {{
            border: 1px solid var(--hf-border) !important;
            border-radius: 12px !important;
            overflow: hidden !important;
            background-color: var(--hf-surface) !important;
        }}

        [data-testid="stDataFrame"] th, div[role="columnheader"] {{
            background-color: var(--hf-surface-container) !important;
            color: var(--hf-text-secondary) !important;
            font-size: 11px !important;
            font-weight: 600 !important;
            letter-spacing: 0.04em !important;
            text-transform: uppercase !important;
            border-bottom: 1px solid var(--hf-border) !important;
            padding: 10px 12px !important;
        }}

        [data-testid="stDataFrame"] td, div[role="gridcell"] {{
            font-size: 13px !important;
            color: var(--hf-text-primary) !important;
            font-feature-settings: "tnum" !important;
            padding: 9px 12px !important;
            border-bottom: 1px solid var(--hf-border) !important;
        }}

        [data-testid="stDataFrame"] tr:last-child td {{ border-bottom: none !important; }}
        [data-testid="stDataFrame"] tr:hover td {{ background-color: var(--hf-surface-container) !important; }}

        /* ── Tabs ── */
        [data-baseweb="tab-list"] {{
            gap: 0.35rem;
            border-bottom: 1px solid var(--hf-border) !important;
            padding-bottom: 0 !important;
        }}

        [data-baseweb="tab"] {{
            font-weight: 500 !important;
            font-size: 14px !important;
            color: var(--hf-text-secondary) !important;
            padding: 0.6rem 1rem !important;
            border-bottom: 2px solid transparent !important;
            transition: color 0.15s ease, border-color 0.15s ease !important;
        }}

        [data-baseweb="tab"]:hover {{
            color: var(--hf-text-primary) !important;
        }}

        [data-baseweb="tab"][aria-selected="true"] {{
            color: var(--hf-primary) !important;
            font-weight: 600 !important;
            border-bottom: 2px solid var(--hf-primary) !important;
        }}

        /* ── Alerts and info boxes ── */
        [data-testid="stAlert"] {{
            border-radius: 10px !important;
            font-size: 14px !important;
        }}

        /* ── Dividers ── */
        hr {{
            border: none !important;
            border-top: 1px solid var(--hf-border) !important;
            margin: 1.25rem 0 !important;
        }}

        /* ── st.container(border=True) ── */
        div[data-testid="stVerticalBlockBorderWrapper"] > div {{
            background-color: var(--hf-surface) !important;
            border: 1px solid var(--hf-border) !important;
            border-radius: 12px !important;
            box-shadow: var(--hf-card-shadow) !important;
            padding: 1.25rem 1.35rem !important;
        }}

        /* ── Metric cards ── */
        div[data-testid="stMetric"] {{
            background-color: var(--hf-surface) !important;
            border: 1px solid var(--hf-border) !important;
            border-radius: 12px !important;
            box-shadow: var(--hf-card-shadow) !important;
            padding: 1rem 1.15rem !important;
            transition: box-shadow 0.15s ease !important;
        }}

        div[data-testid="stMetric"]:hover {{
            box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08) !important;
        }}

        [data-testid="stMetricValue"] {{
            color: var(--hf-text-primary) !important;
            font-feature-settings: "tnum" !important;
            font-variant-numeric: tabular-nums !important;
            font-weight: 700 !important;
            font-size: 1.6rem !important;
        }}

        [data-testid="stMetricLabel"] {{
            color: var(--hf-text-secondary) !important;
            font-size: 12px !important;
            font-weight: 500 !important;
            letter-spacing: 0.03em !important;
            text-transform: uppercase !important;
        }}

        /* ── Buttons ── */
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
            background: linear-gradient(135deg, var(--hf-primary) 0%, var(--hf-primary-hover) 100%) !important;
            border: 1px solid var(--hf-primary) !important;
            color: #ffffff !important;
            font-weight: 600 !important;
            box-shadow: 0 2px 8px rgba(0, 74, 198, 0.25) !important;
        }}

        div[data-testid="stButton"] > button[kind="primary"]:hover,
        div[data-testid="stFormSubmitButton"] > button[kind="primary"]:hover {{
            box-shadow: 0 4px 14px rgba(0, 74, 198, 0.35) !important;
            transform: translateY(-1px) !important;
        }}

        div[data-testid="stButton"] > button:not([kind="primary"]),
        div[data-testid="stFormSubmitButton"] > button:not([kind="primary"]) {{
            background-color: var(--hf-surface) !important;
            border: 1px solid var(--hf-border) !important;
            color: var(--hf-text-primary) !important;
        }}

        div[data-testid="stButton"] > button:not([kind="primary"]):hover {{
            background-color: var(--hf-surface-container) !important;
            border-color: var(--hf-primary) !important;
        }}

        /* ── Toggle / Checkbox ── */
        [data-testid="stToggle"] span[data-checked="true"] {{
            background-color: var(--hf-primary) !important;
        }}

        /* ── Sidebar enhancements ── */
        section[data-testid="stSidebar"] {{
            background-color: var(--hf-sidebar-bg) !important;
            border-right: 1px solid var(--hf-sidebar-border) !important;
            min-width: 17.5rem !important;
            width: 17.5rem !important;
        }}

        /* ── File uploader ── */
        [data-testid="stFileUploadDropzone"] {{
            border: 2px dashed var(--hf-border) !important;
            border-radius: 12px !important;
            background-color: var(--hf-surface-container-low) !important;
            transition: border-color 0.15s ease !important;
        }}

        [data-testid="stFileUploadDropzone"]:hover {{
            border-color: var(--hf-primary) !important;
        }}

        /* ── Selectbox option highlight ── */
        [data-baseweb="menu"] li:hover {{
            background-color: var(--hf-surface-container) !important;
        }}
        [data-baseweb="menu"] li[aria-selected="true"] {{
            background-color: var(--hf-info-bg) !important;
            color: var(--hf-primary) !important;
        }}

        /* ── Progress / spinner ── */
        [data-testid="stSpinner"] {{ color: var(--hf-primary) !important; }}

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
            .block-container, [data-testid="stMainBlockContainer"] {{
                padding: 1rem 1rem 2rem !important;
            }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_topbar(user_name: str = "") -> None:
    """Render the compact utility bar shown above every workspace page."""
    display_name = escape(user_name or "Alex Rivera")
    initials = "".join(part[0].upper() for part in display_name.split()[:2]) or "AR"
    search_icon = get_icon("search", size=16, color="var(--hf-text-secondary)")
    bell_icon = get_icon("bell", size=18, color="var(--hf-text-secondary)")

    st.markdown(
        f"""
        <div class="hf-shell-topbar">
            <div class="hf-shell-search">{search_icon} Search candidates, jobs, or reports...</div>
            <div class="hf-shell-actions">
                <span class="hf-shell-icon-btn" title="Notifications">{bell_icon}</span>
                <span class="hf-shell-user">
                    <span class="hf-shell-avatar">{initials}</span>{display_name}
                </span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_page_header(title: str, description: str, section: str = "") -> None:
    """Render a page heading matching HireFlow design standards (24px bold title + gray subtitle)."""
    if section:
        st.markdown(f'<div class="hf-breadcrumb">Dashboard &gt; {escape(section)}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="hf-page-title">{escape(title)}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="hf-page-subtitle">{escape(description)}</div>', unsafe_allow_html=True)
