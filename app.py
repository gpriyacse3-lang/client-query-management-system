import streamlit as st
from database import create_tables
from auth_service import register_user, login_user
from query_service import (
    add_query,
    get_client_queries,
    get_all_queries,
    update_status
)

create_tables()

# Session setup
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.username = ""
    st.session_state.role = ""

st.title("DS Client Query Management System")

# ---------- LOGIN / REGISTER ----------
if not st.session_state.logged_in:
    tab1, tab2 = st.tabs(["Login", "Register"])

    with tab1:
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            result = login_user(username, password)
            if result:
                st.session_state.logged_in = True
                st.session_state.username = username
                st.session_state.role = result[0]
                st.rerun()
            else:
                st.error("Invalid login")

    with tab2:
        new_user = st.text_input("New Username")
        new_pass = st.text_input("New Password", type="password")
        role = st.selectbox("Role", ["client", "management"])

        if st.button("Register"):
            if register_user(new_user, new_pass, role):
                st.success("User registered")
            else:
                st.error("Username exists")

# ---------- DASHBOARD ----------
else:
    st.sidebar.success(f"Logged in as {st.session_state.role}")

    # -------- CLIENT DASHBOARD --------
    if st.session_state.role == "client":
        menu = st.sidebar.selectbox(
            "Menu", ["Create Query", "My Queries"]
        )

        if menu == "Create Query":
           
            issue = st.text_area("Issue")

            if st.button("Submit"):
                if issue:
                    add_query(st.session_state.username, issue)
                    st.success("Query submitted")
                else :
                    st.warning("issue cannot be empty")

        elif menu == "My Queries":
            data = get_client_queries(st.session_state.username)
            col1, col2, col3, col4 = st.columns(4)
            col1.write("Query ID")
            col2.write("Issue")
            col3.write("Status")
            col4.write("Created At")

            for q in data:
                col1, col2, col3, col4 = st.columns(4)
                col1.write(q[0])
                col2.write(q[1])
                col3.write(q[2])
                col4.write(q[3])


    # -------- MANAGEMENT DASHBOARD --------
    else:
        menu = st.sidebar.selectbox(
            "Menu", ["All Queries", "Update Status"]
        )

        if menu == "All Queries":
            data = get_all_queries()
            col1, col2, col3, col4, col5 = st.columns(5)
            col1.write("Query ID")
            col2.write("Name")
            col3.write("Issue")
            col4.write("Status")
            col5.write("Created At")

            for q in data:
                col1, col2, col3, col4, col5 = st.columns(5)
                col1.write(q[0])
                col2.write(q[1])
                col3.write(q[2])
                col4.write(q[3])
                col5.write(q[4])


        elif menu == "Update Status":
            qid = st.number_input("Query ID", min_value=1)
            status = st.selectbox(
                "Status", ["Open", "In Progress", "Closed"]
            )

            if st.button("Update"):
                data = update_status(qid, status)
                if data == 0:
                    st.error("Query ID does not exist")
                else:
                    st.success("Status updated")

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

