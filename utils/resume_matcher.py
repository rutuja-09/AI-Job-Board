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

def get_matching_skills(
    resume_text,
    skills_text
):

    resume_words = set(
        resume_text.lower().split()
    )

    job_words = set(
        str(skills_text).lower().split(",")
    )

    matched = []

    for skill in job_words:

        skill = skill.strip()

        if skill and skill in resume_words:
            matched.append(skill)

    return matched

def get_missing_skills(
    resume_text,
    skills_text
):

    resume_words = set(
        resume_text.lower().split()
    )

    job_words = set(
        str(skills_text).lower().split(",")
    )

    missing = []

    for skill in job_words:

        skill = skill.strip()

        if skill and skill not in resume_words:
            missing.append(skill)

    return missing