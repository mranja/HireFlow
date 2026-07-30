"""HireFlow Analytics Streamlit application entry point."""

from __future__ import annotations

import streamlit as st
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
load_dotenv()

from components.sidebar import render_sidebar
from components.ui import apply_design_system, render_topbar
from pages import Analytics, Candidates, Dashboard, Departments, Interviews, Reports

PAGE_ROUTES = {
    "Dashboard": Dashboard.render_page,
    "Candidates": Candidates.render_page,
    "Interviews": Interviews.render_page,
    "Departments": Departments.main,
    "Analytics": Analytics.render_page,
    "Reports": Reports.render_page,
}


def main() -> None:
    """Render the main HireFlow Analytics application with page navigation."""
    st.set_page_config(
        page_title="HireFlow Analytics",
        layout="wide",
    )
    apply_design_system()

    selected_page = render_sidebar()
    render_topbar()
    page_handler = PAGE_ROUTES.get(selected_page)
    if page_handler is None:
        st.info("Select a page from the sidebar to continue.")
        return

    page_handler()


if __name__ == "__main__":
    main()
