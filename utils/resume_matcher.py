import re

import pdfplumber
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def extract_resume_text(pdf_file):

    text = ""

    with pdfplumber.open(pdf_file) as pdf:

        for page in pdf.pages:
            text += page.extract_text() or ""

    return text


def get_job_recommendations(resume_text, df):

    jobs_text = (
        df["title"].fillna("")
        + " "
        + df["skills"].fillna("")
        + " "
        + df["job_tags"].fillna("")
        + " "
        + df["description"].fillna("")
    )

    resume_text = resume_text.lower()
    jobs_text = jobs_text.str.lower()

    corpus = [resume_text] + jobs_text.tolist()

    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    vectors = vectorizer.fit_transform(
        corpus
    )

    similarity_scores = cosine_similarity(
        vectors[0:1],
        vectors[1:]
    )[0]

    df = df.copy()

    df["match_score"] = (
        similarity_scores * 100
    ).round(2)

    return df.sort_values(
        "match_score",
        ascending=False
    ).head(10)

# Values in the job data that mean "no skills listed"
NO_SKILLS = {"", "none", "nan", "not mentioned"}


def split_skills(skills_text):
    """Return the job's skills in lower case, in order and without repeats."""

    skills = [
        " ".join(skill.split()).rstrip(".")
        for skill in str(skills_text).lower().split(",")
    ]

    return [
        skill
        for skill in dict.fromkeys(skills)
        if skill not in NO_SKILLS
    ]


def has_skill(resume_text, skill):
    """Check for the whole skill, so "java" does not match "javascript"."""

    resume_text = " ".join(resume_text.lower().split())

    return re.search(
        rf"(?<![\w&]){re.escape(skill)}(?![\w+#&])",
        resume_text
    ) is not None


def get_matching_skills(
    resume_text,
    skills_text
):

    return [
        skill
        for skill in split_skills(skills_text)
        if has_skill(resume_text, skill)
    ]


def get_missing_skills(
    resume_text,
    skills_text
):

    return [
        skill
        for skill in split_skills(skills_text)
        if not has_skill(resume_text, skill)
    ]
