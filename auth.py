import streamlit as st
from database import authenticate_user, create_user


def init_session():
    if "user" not in st.session_state:
        st.session_state.user = None


def logout():
    st.session_state.user = None
    st.rerun()


def require_auth(allowed_roles=None):
    init_session()
    if not st.session_state.user:
        st.warning("Please sign in from the Home page to access this workspace.")
        st.stop()
    if allowed_roles and st.session_state.user["role"] not in allowed_roles:
        st.error(f"Access denied. Required role: {', '.join(allowed_roles)}.")
        st.stop()


def render_sidebar_profile():
    if st.session_state.get("user"):
        user = st.session_state.user
        with st.sidebar:
            st.markdown("### Active Session")
            st.write(f"**Name:** {user['full_name']}")
            st.write(f"**Role:** {user['role']}")
            st.write(f"**Department:** {user.get('department', 'Operations')}")
            st.divider()
            if st.button("Sign Out", use_container_width=True):
                logout()


def render_auth_forms():
    tab_login, tab_register = st.tabs(["Sign In", "Create Account"])

    with tab_login:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Sign In", type="primary", use_container_width=True)
            if submitted:
                user = authenticate_user(username, password)
                if user:
                    st.session_state.user = user
                    st.rerun()
                else:
                    st.error("Invalid username or password.")

        st.caption("Demo Accounts — Admin: admin / admin123 | Engineer: engineer / eng123 | User: user / user123")

    with tab_register:
        with st.form("register_form"):
            new_name = st.text_input("Full Name")
            new_dept = st.text_input("Department", value="Engineering")
            new_user = st.text_input("Username")
            new_pass = st.text_input("Password", type="password")
            reg_submitted = st.form_submit_button("Register Account", use_container_width=True)
            if reg_submitted:
                if not new_name.strip() or not new_user.strip() or not new_pass.strip():
                    st.error("Full name, username, and password are required.")
                else:
                    ok, msg = create_user(new_user, new_name, new_pass, department=new_dept or "General", role="User")
                    if ok:
                        st.success(msg + " You can now sign in.")
                    else:
                        st.error(msg)
