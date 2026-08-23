import os
from dotenv import load_dotenv
import google.generativeai as genai
import streamlit as st

def get_model(api_key):

    genai.configure(
        api_key=api_key
    )

    return genai.GenerativeModel(
        "gemini-3.6-flash"
    )

@st.cache_data
def explain_job_match(
    resume_text,
    job_title,
    skills,
    missing_skills,
    api_key
):

    prompt = f"""
    Resume:
    {resume_text[:3000]}

    Job Title:
    {job_title}

    Required Skills:
    {skills}

    Missing Skills:
    {missing_skills}

    Explain:
    1. Why this job matches.
    2. What strengths the candidate has.
    3. What skills are missing.
    4. How to improve the match score.

    Keep answer under 120 words.
    """

    try:
        model = get_model(api_key)

        response = model.generate_content(
            prompt
        )
        return response.text

    except Exception:
        return """
    ⚠️ AI Analysis temporarily unavailable.

    Gemini quota may have been exceeded.
    Please try again later.
    """


def ask_ai(question, api_key):

    try:
        model = get_model(api_key)

        response = model.generate_content(
            question
        )

        return response.text

    except Exception:

        return """
⚠️ Gemini quota exceeded or API unavailable.

Please:
1. Wait a minute and try again
OR
2. Use another Gemini API key

The application is working correctly.
"""