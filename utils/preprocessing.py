import pandas as pd


def clean_jobs(df):
    """
    Clean dataset
    """

    df = df.copy()

    # Replace missing values
    df.fillna("", inplace=True)

    return df


def remove_duplicates(df):
    """
    Remove duplicate jobs
    """

    df = df.drop_duplicates(
        subset=[
            "title",
            "company_name",
            "location"
        ]
    )

    return df


def clean_source(source):

    source = str(source).lower()

    if "linkedin" in source:
        return "LinkedIn"

    elif "indeed" in source:
        return "Indeed"

    elif "naukri" in source:
        return "Naukri"

    elif "internshala" in source:
        return "Internshala"

    else:
        return "Other"


def generate_tags(skill_text, min_exp):

    skill_text = str(skill_text).lower()

    tags = []

    if "python" in skill_text:
        tags.append("Python")

    if "sql" in skill_text:
        tags.append("SQL")

    if "machine learning" in skill_text:
        tags.append("Machine Learning")

    if "deep learning" in skill_text:
        tags.append("Deep Learning")

    if "generative ai" in skill_text:
        tags.append("Generative AI")

    if "power bi" in skill_text:
        tags.append("Power BI")

    if "tableau" in skill_text:
        tags.append("Tableau")

    if "spark" in skill_text:
        tags.append("Spark")

    if "pyspark" in skill_text:
        tags.append("PySpark")

    if "tensorflow" in skill_text:
        tags.append("TensorFlow")

    if "aws" in skill_text:
        tags.append("AWS")

    if "azure" in skill_text:
        tags.append("Azure")

    # Experience Tag
    try:
        exp = float(min_exp)

        if exp <= 1:
            tags.append("Fresher")

    except:
        pass

    if len(tags) == 0:
        return "Other"
    return ", ".join(tags)