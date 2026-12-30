# 🚀 AI Powered Job Board

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)
![Gemini](https://img.shields.io/badge/Google-Gemini-orange)
![SQLite](https://img.shields.io/badge/Database-SQLite-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## 🌐 Live Demo

🔗 **Deployed Web App Link:**  
https://ai-job-board-ga2iw5wr3mxuyxsnhndkzp.streamlit.app/

🎥 **Project Video Link:**  
https://drive.google.com/file/d/1FPC7s0k9B437SKQBqeI9AnZdy1tb5Xnn/view?usp=drive_link

---

# 📌 Project Overview

AI Powered Job Board is an intelligent job discovery and career assistance platform built using Streamlit, Google Gemini AI, and SQLite.

The platform aggregates job opportunities from multiple job portals, tags each job by skill and experience using keyword rules, and helps users discover relevant opportunities through resume matching, personalized recommendations, skill-gap analysis, and conversational AI assistance.

The application combines data analytics, natural language processing, recommendation systems, and interactive visualizations to provide an enhanced job-search experience for students, freshers, and professionals.

---

# 🎯 Why This Project?

Job seekers often need to browse multiple platforms, analyze job requirements, identify missing skills, and tailor their resumes for different opportunities.

This project centralizes the job discovery process by combining job aggregation, AI-powered resume analysis, personalized recommendations, and conversational career assistance into a single platform.

---

# ⭐ Project Highlights

- Built an end-to-end AI-powered job discovery platform using Streamlit and Gemini AI.
- Built on a dataset of 46,189 job listings, mostly from LinkedIn.
- Developed resume matching functionality using TF-IDF text similarity scoring.
- Implemented rule-based job tagging by skill and experience level.
- Created an interactive analytics dashboard for job market insights and trend analysis.
- Developed an AI Job Assistant for career guidance, resume improvement suggestions, and interview preparation.
- Deployed the application on Streamlit Community Cloud with GitHub-based CI/CD integration.

---


# ✨ Features

## 🔐 Authentication

- User Registration
- User Login
- Session Management
- Secure Logout Functionality

---

## 📋 Multi-Platform Job Search

The dataset contains 46,189 job listings:

| Source | Jobs |
|---|---|
| LinkedIn | 34,518 |
| Internshala | 310 |
| Indeed | 8 |
| Naukri | 6 |
| Other sites | 11,347 |

Features:

- Search by Job Title
- Filter by Source
- Filter by Domain
- Filter by Location
- Filter by Skills
- Filter by Experience

---

## 🏷️ Job Tagging

Jobs are tagged with keyword rules, not with an AI model. The rules check each job's listed skills and its minimum experience.

Example Tags:

- Python
- SQL
- Machine Learning
- Generative AI
- Power BI
- Fresher (one year of experience or less)

The skills and domain of each job come from the source dataset.

---

## 📄 Resume Matcher

Users can upload their resume and:

- Extract the text automatically
- Compare resume against job requirements
- Calculate matching scores
- View recommended jobs

---

## 🎯 Personalized Recommendations

The text of the resume is compared with each job's:

- Title
- Skills
- Tags
- Description

The 10 closest matches are recommended.

---

## 💬 AI Job Assistant

Powered by Google Gemini AI.

Example Questions:

- Am I suitable for this job?
- What skills am I missing?
- Explain this job description.
- Which jobs should I apply for?
- Compare two jobs.
- How should I prepare for this role?
- How can I improve my resume?

---

## 📊 Skill Gap Analysis

The system identifies:

- Missing Skills
- Recommended Skills
- Learning Areas
- Improvement Suggestions

---

## 📈 Interactive Analytics Dashboard

Provides insights into:

- Total Jobs Available
- Domain-wise Job Distribution
- Source-wise Job Distribution
- Company Statistics
- Location Analysis
- Market Trends

---

# 🛠 Technology Stack

| Layer | Technologies |
|---------|------------|
| Frontend | Streamlit |
| Backend | Python |
| Database | SQLite (user accounts only) |
| Job Data | Parquet files |
| AI / LLM | Google Gemini |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-Learn |
| Resume Parsing | PDFPlumber, PDFMiner |
| Visualization | Plotly |
| Deployment | Streamlit Community Cloud |

---

# 🏗 Architecture & Implementation

## Project Structure

```text
AI-Job-Board/
│
├── data/
├── database/
├── pages/
├── tests/
├── utils/
│
├── .env.example
├── .gitignore
├── app.py
├── preprocess_data.py
├── requirements.txt
└── README.md
```

---

## Application Workflow

```text
                ┌─────────────────┐
                │ Job Datasets    │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │ Data Cleaning   │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │ Rule-Based      │
                │ Job Tagging     │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │ Parquet Files   │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │ Streamlit App   │
                └────────┬────────┘
                         │
       ┌─────────────────┼─────────────────┐
       ▼                 ▼                 ▼
 Browse Jobs      Resume Matcher    AI Assistant
```

---

# 🧠 Matching & AI Components

## 1. Job Tagging (rule-based)

`generate_tags` in `utils/preprocessing.py` looks for known keywords in each job's skills and adds a matching tag. It also adds a "Fresher" tag to jobs that need one year of experience or less.

The tags are used for filtering and as part of the text compared during resume matching. Gemini is not used in this step.

---

## 2. Resume Analysis

Uploaded resumes are parsed using PDFPlumber and PDFMiner.

The extracted text is used for job matching.

---

## 3. Recommendation Engine

The recommendation engine compares:

```text
Resume text
      VS
Job title + skills + tags + description
```

It uses TF-IDF, which gives more weight to words that are rare across all jobs, and cosine similarity to score how close each job is to the resume. It matches words, not meaning, so a job that uses different words for the same skill can score lower.

---

## 4. AI Job Assistant

The assistant uses Gemini API to provide:

- Job explanations
- Skill-gap analysis
- Interview guidance
- Career recommendations
- Resume improvement suggestions

---

# 📊 Data Processing Pipeline

The job dataset is processed through:

1. Data Cleaning
2. Missing Value Handling
3. Duplicate Detection
4. Rule-Based Tag Generation
5. Saving the Processed Dataset

Duplicate jobs are removed using:

```python
df.drop_duplicates(
    subset=[
        "title",
        "company_name",
        "location"
    ]
)
```

---

# ⚙️ Setup & Run Instructions

## Clone Repository

```bash
git clone https://github.com/rutuja-09/AI-Job-Board.git
cd AI-Job-Board
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Mac/Linux

```bash
python -m venv venv
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Add a Gemini API Key

The AI features need your own Gemini API key. Start the app, open the **AI Job Assistant** page and enter the key there. It is kept for the current session, and the Resume Matcher uses it too.

---

## Run Application

```bash
streamlit run app.py
```

---

# 🔒 Security Considerations

- Users enter their own Gemini API key in the app. It is kept in the Streamlit session.
- `.env` files are excluded through `.gitignore`.
- No personal API keys are committed to GitHub.

---

# ⚠ Known Limitations

### AI Response Variability

Gemini responses may vary slightly across executions.

### Dataset Dependency

Recommendations depend on the jobs available in the dataset.

### Resume Quality

Matching accuracy depends on the structure and quality of uploaded resumes.

### SQLite Scalability

SQLite is sufficient for prototypes but may not be suitable for large-scale production deployments.

### API Rate Limits

Gemini API usage is subject to quota and rate limitations.

---

# 🚀 Future Enhancements

- Job Alert Notifications
- Resume Score Calculator
- ATS Compatibility Analysis
- Bookmark & Save Jobs
- Personalized Learning Roadmaps
- Embedding-Based Job Recommendation Engine
- Admin Dashboard
- PostgreSQL Integration
- Real-Time Job Scraping Pipeline
- Advanced Analytics Dashboard

---

# 👩‍💻 Author

**Rutuja Santosh Waghmare**

Data Engineer | AI & Data Analytics Enthusiast

🔗 GitHub: https://github.com/rutuja-09

🔗 LinkedIn: https://www.linkedin.com/in/rutuja-waghmare-986aa6173/

---

# 📜 License

This project is intended for educational, research, and portfolio purposes.

