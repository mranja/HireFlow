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

from backend.database.database import get_all_candidates as load_candidates
from backend.database.database import get_all_candidates
from components.filters import GlobalFilterOptions, set_global_filter_options
from components.sidebar import normalize_page_selection, render_sidebar
from components.ui import apply_design_system, render_topbar
from pages import Analytics, Candidates, Dashboard, Departments, Interviews, RecruitmentPipeline, Reports, Settings

PAGE_ROUTES = {
    "Dashboard": Dashboard.render_page,
    "Candidates": Candidates.render_page,
    "Interviews": Interviews.render_page,
    "Departments": Departments.main,
    "Analytics": Analytics.render_page,
    "Reports": Reports.render_page,
    "Recruitment Pipeline": RecruitmentPipeline.main,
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
    candidates = get_all_candidates()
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
