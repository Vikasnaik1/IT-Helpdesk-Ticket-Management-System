import streamlit as st
from database import init_db, get_all_tickets
from auth import init_session, render_auth_forms, render_sidebar_profile
from styles import apply_custom_styles, render_metric_card

st.set_page_config(
    page_title="IT Helpdesk & Ticket Management System",
    layout="wide",
    initial_sidebar_state="expanded",
)

init_db()
init_session()
apply_custom_styles()
render_sidebar_profile()

st.title("IT Helpdesk & Ticket Management System")
st.markdown("Centralized incident tracking, structured categorization, priority routing, and database-backed resolution workflows.")
st.divider()

if not st.session_state.user:
    col_left, col_center, col_right = st.columns([1, 1.3, 1])
    with col_center:
        render_auth_forms()
else:
    user = st.session_state.user
    tickets = get_all_tickets()
    open_cnt = sum(1 for t in tickets if t["status"] in ["Open", "In Progress"])
    resolved_cnt = sum(1 for t in tickets if t["status"] in ["Resolved", "Closed"])

    st.success(f"Authenticated as **{user['full_name']}** | Role: **{user['role']}**")

    m1, m2, m3 = st.columns(3)
    with m1:
        render_metric_card("System Tickets", len(tickets), "Total records in database")
    with m2:
        render_metric_card("Active Queue", open_cnt, "Open & In-Progress incidents")
    with m3:
        render_metric_card("Resolved Incidents", resolved_cnt, "Completed & closed tickets")

    st.markdown("### Role-Based Workspaces")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.info("**1. User Dashboard**\n\nRaise new IT support tickets, customize or accept auto-detected category and priority, and track resolution history.")
    with c2:
        st.info("**2. Engineer Dashboard**\n\nFilter prioritized queues by category, priority, and status; assign engineers; and document resolution notes.")
    with c3:
        st.info("**3. Admin Dashboard**\n\nAnalyze category/priority distribution, oversee SLA metrics, manage user roles, and export CSV reports.")
