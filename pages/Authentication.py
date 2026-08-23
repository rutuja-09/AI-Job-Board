import streamlit as st

from database.db import (
    create_user,
    login_user,
    create_users_table
)

# Create table if not exists
create_users_table()



st.set_page_config(
    page_title="Authentication",
    page_icon="🔐",
    layout="wide"
)

# -----------------------------
# HIDE SIDEBAR ON LOGIN PAGE
# -----------------------------

st.markdown(
    """
    <style>

    [data-testid="stSidebar"] {
        display: none;
    }

    [data-testid="collapsedControl"] {
        display: none;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# -----------------------------
# Already Logged In
# -----------------------------
if st.session_state.get(
    "logged_in",
    False
):

    st.switch_page(
        "app.py"
    )

# -----------------------------
# PAGE LAYOUT
# -----------------------------

left, right = st.columns([1.2, 1])

# -----------------------------
# LEFT PANEL
# -----------------------------

with left:

    st.title("🤖 AI Powered Job Board")

    st.markdown("""
### Find the right job using AI

✅ Resume Matcher

✅ AI Job Assistant

✅ Job Recommendations

✅ Skill Gap Analysis

✅ Interview Preparation

---

### Features

- Upload Resume
- Get Job Recommendations
- Analyze Skill Gaps
- Compare Opportunities
- AI Career Guidance
- Interview Preparation

---

### Dataset

10,000+ Jobs Analyzed
""")

# -----------------------------
# RIGHT PANEL
# -----------------------------

with right:

    tab1, tab2 = st.tabs(
        ["🔐 Login", "📝 Sign Up"]
    )

    # =========================
    # LOGIN TAB
    # =========================

    with tab1:

        with st.form("login_form"):

            login_email = st.text_input(
                "Email"
            )

            login_password = st.text_input(
                "Password",
                type="password"
            )

            login_btn = st.form_submit_button(
                "Login"
            )

        if login_btn:

            user = login_user(
                login_email.strip(),
                login_password.strip()
            )

            if user:

                st.session_state["logged_in"] = True
                st.session_state["user_name"] = user[1]
                st.session_state["user_email"] = user[2]

                st.switch_page(
                    "app.py"
                )

            else:

                st.error(
                    "Invalid Email or Password"
                )

    # =========================
    # SIGNUP TAB
    # =========================

    with tab2:

        with st.form("signup_form"):

            signup_name = st.text_input(
                "Name"
            )

            signup_email = st.text_input(
                "Email"
            )

            signup_password = st.text_input(
                "Password",
                type="password"
            )

            signup_btn = st.form_submit_button(
                "Create Account"
            )

        if signup_btn:

            try:

                create_user(
                    signup_name.strip(),
                    signup_email.strip(),
                    signup_password.strip()
                )

                st.success(
                    "Account Created Successfully"
                )

            except Exception:

                st.error(
                    "Email already exists"
                )