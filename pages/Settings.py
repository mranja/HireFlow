"""Settings workspace styled to match the HireFlow reference screens."""

from __future__ import annotations

import streamlit as st

from components.ui import apply_design_system, render_page_header


def _settings_card(title: str, description: str) -> None:
    st.markdown(
        f'<div class="hf-section-title">{title}</div>'
        f'<div class="hf-page-subtitle" style="margin-bottom:.8rem!important">{description}</div>',
        unsafe_allow_html=True,
    )


def render_page() -> None:
    """Render account, workspace, notification, and security controls."""
    apply_design_system()
    render_page_header("Settings", "Manage your workspace preferences and account controls.", "Settings")

    profile_tab, notifications_tab, security_tab = st.tabs(
        ["Profile & workspace", "Notifications", "Security"]
    )
    with profile_tab:
        with st.container(border=True):
            _settings_card("Profile settings", "Update how your HireFlow account appears to teammates.")
            first_name, last_name = st.columns(2, gap="medium")
            first_name.text_input("First name", value="Alex")
            last_name.text_input("Last name", value="Rivera")
            st.text_input("Work email", value="alex.rivera@hireflow.example")
            st.text_input("Role", value="Recruiting Manager", disabled=True)
            st.button("Save profile", type="primary")
        st.write("")
        with st.container(border=True):
            _settings_card("Workspace & Appearance", "Control your recruitment workspace defaults and visual theme.")
            st.text_input("Workspace name", value="HireFlow Recruitment")
            st.selectbox("Default landing page", ["Dashboard", "Candidates", "Interviews", "Analytics"])
            st.selectbox("Time zone", ["Asia/Kolkata", "UTC", "America/New_York", "Europe/London"])
            current_theme = st.session_state.get("theme", "light")
            theme_choice = st.selectbox(
                "Theme Mode",
                ["Light Mode", "Dark Mode"],
                index=0 if current_theme == "light" else 1,
                key="settings_theme_mode_select",
            )
            new_theme = "dark" if theme_choice == "Dark Mode" else "light"
            if new_theme != current_theme:
                st.session_state["theme"] = new_theme
                st.rerun()
            st.button("Save workspace")

    with notifications_tab:
        with st.container(border=True):
            _settings_card("Notification preferences", "Choose which hiring updates should reach you.")
            st.toggle("Interview reminders", value=True)
            st.toggle("New candidate updates", value=True)
            st.toggle("Offer and acceptance updates", value=True)
            st.toggle("Weekly analytics summary", value=False)
            st.button("Save notification preferences", type="primary")
    with security_tab:
        with st.container(border=True):
            _settings_card("Security", "Protect your account and manage access preferences.")
            st.toggle("Two-factor authentication", value=False)
            st.button("Change password")
            st.button("Sign out of other sessions")
            st.caption("Security changes apply after confirmation by the identity service.")


if __name__ == "__main__":
    st.set_page_config(page_title="Settings | HireFlow Analytics", layout="wide")
    render_page()
