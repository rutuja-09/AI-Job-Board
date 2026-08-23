import streamlit as st


def show_sidebar():

    with st.sidebar:

        st.markdown("### 👤 User")

        st.write(
            st.session_state.get(
                "user_name",
                "Guest"
            )
        )

        st.divider()

        st.page_link(
            "app.py",
            label="Home"
        )

        st.page_link(
            "pages/Browse_Jobs.py",
            label="Browse Jobs"
        )

        st.page_link(
            "pages/Resume_Matcher.py",
            label="Resume Matcher"
        )

        st.page_link(
            "pages/AI_Job_Assistant.py",
            label="AI Job Assistant"
        )

        st.divider()

        if st.button(
            "🚪 Logout",
            use_container_width=True
        ):

            st.session_state.clear()

            st.switch_page(
                "pages/Authentication.py"
            )