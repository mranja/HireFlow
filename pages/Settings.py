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
            c1, c2 = st.columns(2, gap="medium")
            fname = c1.text_input("First name", value=st.session_state.get("user_name", "Alex Rivera").split()[0])
            lname_val = st.session_state.get("user_name", "Alex Rivera").split()[-1] if len(st.session_state.get("user_name", "Alex Rivera").split()) > 1 else ""
            lname = c2.text_input("Last name", value=lname_val)
            email_val = st.text_input("Work email", value=st.session_state.get("user_email", "alex.rivera@hireflow.example"))
            st.text_input("Role", value="Recruiting Manager", disabled=True)
            if st.button("Save profile", type="primary", key="btn_save_profile"):
                full_name = f"{fname.strip()} {lname.strip()}".strip() or "Alex Rivera"
                st.session_state["user_name"] = full_name
                st.session_state["user_email"] = email_val.strip()
                st.success("Profile settings updated successfully.")
                st.rerun()

        st.write("")
        with st.container(border=True):
            _settings_card("Workspace & Appearance", "Control your recruitment workspace defaults and visual theme.")
            ws_name = st.text_input("Workspace name", value=st.session_state.get("workspace_name", "HireFlow Recruitment"))
            landing_page = st.selectbox("Default landing page", ["Dashboard", "Candidates", "Interviews", "Analytics"], key="settings_landing")
            tz = st.selectbox("Time zone", ["Asia/Kolkata", "UTC", "America/New_York", "Europe/London"], key="settings_tz")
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
            if st.button("Save workspace", key="btn_save_ws"):
                st.session_state["workspace_name"] = ws_name
                st.success("Workspace preferences saved.")

    with notifications_tab:
        with st.container(border=True):
            _settings_card("Notification preferences", "Choose which hiring updates should reach you.")
            st.toggle("Interview reminders", value=True, key="notif_reminders")
            st.toggle("New candidate updates", value=True, key="notif_candidates")
            st.toggle("Offer and acceptance updates", value=True, key="notif_offers")
            st.toggle("Weekly analytics summary", value=False, key="notif_summary")
            if st.button("Save notification preferences", type="primary", key="btn_save_notif"):
                st.success("Notification preferences saved successfully.")

    with security_tab:
        with st.container(border=True):
            _settings_card("Security", "Protect your account and manage access preferences.")
            st.toggle("Two-factor authentication", value=False, key="sec_2fa")
            if st.button("Change password", key="btn_change_pwd"):
                st.success("Password update link has been sent to your registered email.")
            if st.button("Sign out of other sessions", key="btn_signout_other"):
                st.info("Signed out of all other active browser sessions.")


if __name__ == "__main__":
    st.set_page_config(page_title="Settings | HireFlow Analytics", layout="wide")
    render_page()
