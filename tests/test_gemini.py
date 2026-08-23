from utils.gemini_helper import explain_job_match

result = explain_job_match(
    "Python SQL Azure Databricks",
    "Data Engineer",
    "Python, SQL, Azure, Databricks",
    ["Spark", "Kafka"]
)

print(result)