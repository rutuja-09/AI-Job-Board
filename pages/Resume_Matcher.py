from utils.gemini_helper import explain_job_match
import streamlit as st

from utils.data_loader import load_jobs


from utils.resume_matcher import (
    extract_resume_text,
    get_job_recommendations,
    get_matching_skills,
    get_missing_skills
)

from utils.sidebar import show_sidebar

st.set_page_config(
    page_title="Resume Matcher",
    page_icon="📄",
    layout="wide"
)

st.markdown("""
<style>
[data-testid="stSidebarNav"] {
    display: none;
}
</style>
""", unsafe_allow_html=True)

show_sidebar()

df = load_jobs()

st.title("📄 AI Resume Matcher")



uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

# --------------------------------------------------
# Process Resume Only When New File Uploaded
# --------------------------------------------------

if uploaded_file:

    resume_text = extract_resume_text(
        uploaded_file
    )



    recommendations = get_job_recommendations(
        resume_text,
        df
    )

    # Save to session
    st.session_state["resume_text"] = resume_text
    st.session_state["recommendations"] = recommendations
    st.session_state["resume_uploaded"] = True

# --------------------------------------------------
# Show Existing Results From Session State
# --------------------------------------------------

if st.session_state.get("resume_uploaded", False):

    resume_text = st.session_state["resume_text"]
    recommendations = st.session_state["recommendations"]

    st.success("Resume uploaded successfully!")

    st.subheader("🎯 Recommended For You")

    chart_df = recommendations.head(10)

    st.bar_chart(
        chart_df.set_index("title")["match_score"]
    )

    for idx, row in recommendations.iterrows():

        with st.expander(
            f"{row['title']} | Match Score: {row['match_score']}%"
        ):

            matched_skills = get_matching_skills(
                resume_text,
                row["skills"]
            )

            missing_skills = get_missing_skills(
                resume_text,
                row["skills"]
            )

            st.write(
                f"🏢 Company: {row['company_name']}"
            )

            st.write(
                f"📍 Location: {row['location']}"
            )

            st.progress(
                min(int(row["match_score"]), 100)
            )

            st.write(
                f"🎯 Match Score: {row['match_score']}%"
            )

            st.write(
                f"🧠 Skills: {row['skills']}"
            )

            st.write(
                f"✅ Matched Skills: {', '.join(matched_skills)}"
            )

            st.write(
                f"❌ Missing Skills: {', '.join(missing_skills[:5])}"
            )

            if st.button(
                f"Generate AI Analysis - {row['title']}",
                key=f"ai_btn_{idx}"
            ):

                with st.spinner(
                    "Generating AI Insights..."
                ):

                    api_key = st.session_state.get(
                        "user_api_key"
                    )

                    if not api_key:

                        st.warning(
                            "Enter API Key in AI Job Assistant page first"
                        )

                    else:

                        ai_explanation = explain_job_match(
                            resume_text,
                            row["title"],
                            row["skills"],
                            missing_skills,
                            api_key
                        )

                st.info(ai_explanation)

            st.write(
                f"📌 Tags: {row['job_tags']}"
            )

            st.write(
                row["description"][:1000]
            )

else:

    st.info(
        "Upload a resume to see matching jobs."
    )