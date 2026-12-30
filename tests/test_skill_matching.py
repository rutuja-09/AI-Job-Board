"""Checks which job skills are reported as matched or missing for a resume.

Run: python -m pytest tests/test_skill_matching.py
"""
import pytest

from utils.resume_matcher import get_matching_skills, get_missing_skills


@pytest.mark.parametrize("resume, skill", [
    ("Built machine learning models", "Machine Learning"),
    ("Dashboards in Power\nBI and Excel", "Power BI"),
    ("Skills: Python, SQL, Git.", "Python"),
    ("Languages: C++, C#", "C++"),
    ("Languages: C++, C#", "C#"),
    ("Backend in Node.js.", "Node.js"),
    ("Worked with .NET services", ".NET"),
    ("Set up CI/CD pipelines", "CI/CD"),
    ("Version control with Git", "Git."),
])
def test_skill_in_resume_is_matched(resume, skill):
    assert len(get_matching_skills(resume, skill)) == 1
    assert get_missing_skills(resume, skill) == []


@pytest.mark.parametrize("resume, skill", [
    ("JavaScript developer", "Java"),
    ("Experience with MySQL", "SQL"),
    ("Languages: C++ and C#", "C"),
    ("Worked in R&D", "R"),
    ("Machine operator, learning quickly", "Machine Learning"),
])
def test_similar_text_is_not_matched(resume, skill):
    assert get_matching_skills(resume, skill) == []
    assert len(get_missing_skills(resume, skill)) == 1


@pytest.mark.parametrize("skills", [None, "", "None", "Not mentioned", "nan"])
def test_job_without_skills_reports_nothing(skills):
    assert get_matching_skills("Python", skills) == []
    assert get_missing_skills("Python", skills) == []


def test_order_is_kept_and_repeats_are_removed():
    assert get_missing_skills("Excel", "Spark, Kafka, spark, Excel, Airflow") == ["spark", "kafka", "airflow"]
