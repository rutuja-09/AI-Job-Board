import streamlit as st
import pandas as pd

from utils.gemini_helper import ask_ai
from utils.sidebar import show_sidebar

if "messages" not in st.session_state:
    st.session_state.messages = []

st.set_page_config(
    page_title="AI Job Assistant",
    page_icon="🤖",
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

st.title("🤖 AI Job Assistant")

st.subheader("🔑 Gemini API Key")

user_api_key = st.text_input(
    "Enter your Gemini API Key",
    value=st.session_state.get(
        "user_api_key",
        ""
    ),
    type="password",
    key="gemini_key_input"
)

if user_api_key:

    st.session_state["user_api_key"] = user_api_key

    st.success("API Key Saved")

#clear chat button
if st.button("🗑️ Clear Chat"):

    st.session_state.messages = []

    st.rerun()

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.write(msg["content"])


resume_text = st.session_state.get(
    "resume_text",
    ""
)

question = st.chat_input(
    "Ask anything about jobs, resume, skills, or preparation"
)

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.write(question)

    recommendations = st.session_state.get(
        "recommendations",
        pd.DataFrame()
    )

    jobs_context = recommendations.to_string()

    chat_history = ""

    for msg in st.session_state.messages:

        chat_history += (
            f"{msg['role']}: "
            f"{msg['content']}\n"
        )

    prompt = f"""
You are an AI Job Assistant.

Candidate Resume:
{resume_text}

Recommended Jobs:
{jobs_context}

User Question:
{question}

You can help with:

1. Am I suitable for this job?
2. What skills am I missing?
3. Explain this job description.
4. Which jobs should I apply for?
5. How should I prepare for this role?
6. Compare two jobs from the recommended jobs.
7. What should I improve in my resume for this opportunity?

If the question is about:
- resume
- jobs
- skills
- career guidance
- job comparison
- job recommendations

use the resume and recommended jobs provided above.

If the user asks to explain a job description:

- Summarize the role
- Explain responsibilities
- Explain required skills
- Explain experience requirements
- Explain career growth
- Mention suitability based on the resume

If the user asks to compare jobs:

- Compare responsibilities
- Compare required skills
- Compare career growth
- Compare suitability for the candidate
- Recommend the better fit

If the question is a general technical question
(e.g. What is Databricks? What is Kafka? Explain PySpark?),
answer using your own knowledge.

Keep answers clear, concise, and professional.
"""

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            api_key = st.session_state.get(
                "user_api_key"
            )

            if not api_key:

                st.warning(
                    "Please enter Gemini API Key first"
                )

                st.stop()

            answer = ask_ai(
                prompt,
                api_key
            )

            st.write(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )   