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

The platform aggregates job opportunities from multiple job portals, enriches job descriptions using AI-powered skill extraction and classification, and helps users discover relevant opportunities through resume matching, personalized recommendations, skill-gap analysis, and conversational AI assistance.

The application combines data analytics, natural language processing, recommendation systems, and interactive visualizations to provide an enhanced job-search experience for students, freshers, and professionals.

---

# 🎯 Why This Project?

Job seekers often need to browse multiple platforms, analyze job requirements, identify missing skills, and tailor their resumes for different opportunities.

This project centralizes the job discovery process by combining job aggregation, AI-powered resume analysis, personalized recommendations, and conversational career assistance into a single platform.

---

# ⭐ Project Highlights

- Built an end-to-end AI-powered job discovery platform using Streamlit and Gemini AI.
- Integrated job listings from multiple platforms including LinkedIn, Naukri, Indeed, and Internshala.
- Developed resume matching functionality using skill extraction and similarity scoring techniques.
- Implemented AI-driven job classification for automated domain and skill tagging.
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

Supports job listings from:

- LinkedIn
- Naukri
- Indeed
- Internshala

Features:

- Search by Job Title
- Filter by Source
- Filter by Domain
- Filter by Location
- Filter by Skills
- Filter by Experience

---

## 🤖 AI Job Classification

Using Google Gemini AI, job descriptions are analyzed to automatically extract:

- Skills
- Technologies
- Domain
- Experience Requirements
- Job Tags
- Relevant Keywords

Example Tags:

- Python
- SQL
- Machine Learning
- Data Science
- Generative AI
- Freshers

---

## 📄 Resume Matcher

Users can upload their resume and:

- Extract skills automatically
- Compare resume against job requirements
- Calculate matching scores
- View recommended jobs

---

## 🎯 Personalized Recommendations

Recommendations are generated using:

- Resume Skills
- Experience Information
- Domain Matching
- Job Skills Similarity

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
| Database | SQLite |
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
                │ Gemini AI       │
                │ Skill Extraction│
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │ SQLite Database │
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

# 🧠 AI Components

## 1. AI Job Classification

Google Gemini AI processes job descriptions and extracts:

- Skills
- Experience Requirements
- Domains
- Technologies
- Job Tags

The extracted information is stored and used for filtering and recommendations.

---

## 2. Resume Analysis

Uploaded resumes are parsed using PDFPlumber and PDFMiner.

The application extracts:

- Skills
- Technologies
- Experience Information

These signals are used for job matching.

---

## 3. Recommendation Engine

The recommendation engine compares:

```text
Resume Skills
      VS
Job Skills
```

and calculates a relevance score to recommend the most suitable jobs.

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
4. Skill Extraction
5. Domain Classification
6. Tag Generation
7. Database Storage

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

## Configure Environment Variables

Create a file named:

```text
.env
```

Add:

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

---

## Run Application

```bash
streamlit run app.py
```

---

# 🔒 Security Considerations

- API keys are stored using environment variables.
- Sensitive credentials are excluded through `.gitignore`.
- No personal API keys are committed to GitHub.
- Gemini API credentials are securely loaded at runtime.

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

