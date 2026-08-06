"""HireFlow Analytics Streamlit application entry point."""

from __future__ import annotations

import streamlit as st
try:
    from dotenv import load_dotenv
except ImportError:
    def load_dotenv() -> bool:
        """Keep the application runnable when dotenv is not installed."""
        return False

# Load environment variables from .env file if it exists
load_dotenv()

from backend.utils.candidates import load_candidates
from backend.utils.auth import authenticate_user, initialize_auth, register_user
from components.filters import GlobalFilterOptions, set_global_filter_options
from components.sidebar import normalize_page_selection, render_sidebar
from components.ui import apply_design_system, render_topbar
from pages import Analytics, Candidates, Dashboard, Departments, Interviews, Reports, Settings

PAGE_ROUTES = {
    "Dashboard": Dashboard.render_page,
    "Candidates": Candidates.render_page,
    "Interviews": Interviews.render_page,
    "Departments": Departments.main,
    "Analytics": Analytics.render_page,
    "Reports": Reports.render_page,
    "Settings": Settings.render_page,
}


def _initialize_session_state() -> None:
    """Seed the shared Streamlit session state used by the shell and pages."""
    if "theme" not in st.session_state:
        st.session_state["theme"] = "light"
    if "hireflow_sidebar_nav" not in st.session_state:
        st.session_state["hireflow_sidebar_nav"] = "Dashboard"
    if "show_candidate_form" not in st.session_state:
        st.session_state["show_candidate_form"] = False
    if "authenticated" not in st.session_state:
        st.session_state["authenticated"] = True
    if "user_name" not in st.session_state:
        st.session_state["user_name"] = "Alex Rivera"
    if "user_email" not in st.session_state:
        st.session_state["user_email"] = "alex.rivera@hireflow.example"


def _logout() -> None:
    """Reset session user context while maintaining workspace access."""
    st.session_state["authenticated"] = True
    st.session_state["user_name"] = "Guest Recruiter"
    st.session_state["user_email"] = "guest@hireflow.example"
    st.session_state["hireflow_sidebar_nav"] = "Dashboard"


def _render_landing_page() -> None:
    """Render a Stitch-aligned two-panel authentication experience."""
    st.markdown(
        """
        <style>
        .stApp { background: #faf8ff !important; }
        .block-container { max-width: none !important; padding: 0 !important; }
        .hf-auth-copy { color:#eeefff; max-width:560px; margin: auto; padding: 6rem 4rem; }
        .hf-auth-brand { align-items:center; display:flex; gap:12px; font-size:24px; font-weight:700; }
        .hf-auth-logo { align-items:center; background:#fff; border-radius:10px; color:#004ac6; display:inline-flex; font-size:14px; font-weight:800; height:44px; justify-content:center; width:44px; }
        .hf-auth-copy h1 { color:#fff !important; font-size:42px !important; letter-spacing:-.04em !important; line-height:1.08 !important; margin:52px 0 20px !important; }
        .hf-auth-copy p { color:#e7efff; font-size:17px; line-height:1.65; margin:0; }
        .hf-auth-preview { background:rgba(255,255,255,.1); border:1px solid rgba(255,255,255,.23); border-radius:16px; margin-top:44px; padding:20px; }
        .hf-auth-preview-header { border-bottom:1px solid rgba(255,255,255,.18); color:#dbe7ff; font-size:11px; font-weight:700; letter-spacing:.12em; padding-bottom:14px; text-transform:uppercase; }
        .hf-auth-preview-grid { display:grid; gap:12px; grid-template-columns:repeat(3,1fr); padding-top:18px; }
        .hf-auth-preview-card { background:rgba(255,255,255,.08); border:1px solid rgba(255,255,255,.12); border-radius:10px; height:78px; padding:12px; }
        .hf-auth-preview-line { background:rgba(255,255,255,.28); border-radius:99px; height:7px; margin-bottom:11px; width:48%; }
        .hf-auth-preview-value { background:#dbe1ff; border-radius:99px; height:14px; width:72%; }
        .hf-auth-form-wrap { max-width:430px; margin: auto; padding: 3rem 2.5rem; }
        .hf-auth-kicker { color:#004ac6; font-size:13px; font-weight:700; letter-spacing:.08em; text-transform:uppercase; }
        .hf-auth-form-wrap h2 { font-size:28px !important; margin:10px 0 8px !important; }
        .hf-auth-form-wrap .stRadio > div { gap:1rem !important; margin:1.5rem 0 .5rem; }
        div[data-testid="stColumn"]:has(.hf-auth-form-wrap) [data-baseweb="input"] > div { min-height:48px !important; background:#f2f3ff !important; border-color:#c3c6d7 !important; border-radius:12px !important; }
        div[data-testid="stColumn"]:has(.hf-auth-form-wrap) [data-testid="stForm"] { border:0 !important; box-shadow:none !important; background:transparent !important; padding:0 !important; }
        div[data-testid="stColumn"]:has(.hf-auth-form-wrap) [data-testid="stFormSubmitButton"] button { height:48px !important; border-radius:12px !important; }
        @media(max-width:900px) { .hf-auth-copy { padding:3rem 2rem; } .hf-auth-copy h1 { font-size:34px !important; margin-top:32px !important; } }
        </style>
        """,
        unsafe_allow_html=True,
    )
    brand_column, form_column = st.columns([1.08, 0.92], gap=None)
    with brand_column:
        st.markdown(
            """
            <section style="background:linear-gradient(145deg,#2563eb 0%,#004ac6 100%);min-height:100vh;">
              <div class="hf-auth-copy">
                <div class="hf-auth-brand"><span class="hf-auth-logo">HF</span> HireFlow</div>
                <h1>Empower your recruitment with data-driven insights.</h1>
                <p>Organize candidate pipelines, conduct structured interviews, and make faster hiring decisions from one high-performance workspace.</p>
                <div class="hf-auth-preview"><div class="hf-auth-preview-header">Analytics core</div><div class="hf-auth-preview-grid">
                  <div class="hf-auth-preview-card"><div class="hf-auth-preview-line"></div><div class="hf-auth-preview-value"></div></div>
                  <div class="hf-auth-preview-card"><div class="hf-auth-preview-line"></div><div class="hf-auth-preview-value"></div></div>
                  <div class="hf-auth-preview-card"><div class="hf-auth-preview-line"></div><div class="hf-auth-preview-value"></div></div>
                </div></div>
              </div>
            </section>
            """,
            unsafe_allow_html=True,
        )
    with form_column:
        st.markdown('<div class="hf-auth-form-wrap">', unsafe_allow_html=True)
        st.markdown('<div class="hf-auth-kicker">HireFlow Analytics</div><h2>Welcome back</h2><p class="hf-page-subtitle">Access your recruitment workspace and performance insights.</p>', unsafe_allow_html=True)
        mode = st.radio("Account action", ["Sign in", "Create account"], horizontal=True, label_visibility="collapsed")
        if mode == "Sign in":
            with st.form("login_form"):
                email = st.text_input("Corporate email", placeholder="name@company.com", key="login_email")
                password = st.text_input("Password", type="password", placeholder="Enter your password", key="login_password")
                remember = st.checkbox("Remember this device", value=True)
                submitted = st.form_submit_button("Sign in to HireFlow", type="primary", use_container_width=True)
            if submitted:
                user = authenticate_user(email, password)
                if user is None:
                    st.error("Incorrect email or password.")
                else:
                    st.session_state.update(authenticated=True, user_id=user.user_id, user_name=user.name, user_email=user.email, remember_device=remember)
                    st.rerun()
        else:
            with st.form("registration_form", clear_on_submit=True):
                name = st.text_input("Full name", placeholder="Alex Rivera")
                email = st.text_input("Corporate email", placeholder="name@company.com")
                password = st.text_input("Password", type="password", placeholder="At least 8 characters", help="Use at least 8 characters.")
                submitted = st.form_submit_button("Create your account", type="primary", use_container_width=True)
            if submitted:
                try:
                    user = register_user(name, email, password)
                except ValueError as exc:
                    st.error(str(exc))
                else:
                    st.session_state.update(authenticated=True, user_id=user.user_id, user_name=user.name, user_email=user.email)
                    st.rerun()
        st.caption("Secure access for your hiring team. Your password is stored as a one-way hash.")
        st.markdown("</div>", unsafe_allow_html=True)


def main() -> None:
    """Render the main HireFlow Analytics application with page navigation."""
    st.set_option("client.showSidebarNavigation", False)
    st.set_page_config(
        page_title="HireFlow Analytics",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    _initialize_session_state()
    apply_design_system()
    initialize_auth()
    if not st.session_state["authenticated"]:
        _render_landing_page()
        return
    candidates = load_candidates()
    set_global_filter_options(
        GlobalFilterOptions(
            departments=tuple(sorted(candidates["Department"].dropna().unique())),
            positions=tuple(sorted(candidates["Position"].dropna().unique())),
            stages=tuple(sorted(candidates["Current Stage"].dropna().unique())),
        )
    )

    selected_page = normalize_page_selection(render_sidebar(on_logout=_logout))
    render_topbar(st.session_state.get("user_name", ""))
    page_handler = PAGE_ROUTES.get(selected_page)
    if page_handler is None:
        st.info("Select a page from the sidebar to continue.")
        return

    page_handler()


if __name__ == "__main__":
    main()
