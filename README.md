# 🚀 AI Powered Job Board

## 🌐 Working Deployed Prototype

**Live Application:**  
[Add Streamlit Deployment Link Here]



---

## 🎥 Project Explanation Video

**Demo Video:**  
[]

---

# 📌 Project Overview

AI Powered Job Board is an intelligent job discovery platform that helps users find relevant opportunities using Artificial Intelligence.

The platform integrates job listings from multiple job platforms such as LinkedIn, Naukri, Indeed, and Internshala, enriches them using AI-powered analysis, and provides personalized recommendations based on the user's resume.

Users can:

- Browse jobs from multiple platforms
- Filter jobs using AI-generated tags
- Upload resumes for personalized recommendations
- Analyze skill gaps
- Interact with an AI Job Assistant
- Compare job opportunities
- Get interview preparation guidance

---

# ✨ Features

## 🔐 Authentication

- User Registration
- User Login
- Session Management
- Logout Functionality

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

Using Gemini AI, job descriptions are analyzed to automatically extract:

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

Powered by Google Gemini.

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

# 🛠 Technology Stack

## Frontend

- Streamlit

## Backend

- Python

## Database

- SQLite

## AI / LLM

- Google Gemini API

## Data Processing

- Pandas
- NumPy

## Machine Learning

- Scikit-Learn

## Resume Parsing

- PDFPlumber
- PDFMiner

## Visualization

- Plotly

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
├── .env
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
Job Dataset
      │
      ▼
Data Preprocessing
      │
      ▼
Duplicate Removal
      │
      ▼
AI Skill & Tag Extraction
      │
      ▼
SQLite Database
      │
      ▼
Streamlit Application
      │
      ├── Browse Jobs
      ├── Resume Matcher
      ├── AI Assistant
      └── Recommendations
```

---

# 🧠 How AI Components Work

## 1. AI Job Classification

Gemini AI processes job descriptions and extracts:

- Skills
- Experience Requirements
- Domains
- Technologies
- Job Tags

The extracted information is stored and used for filtering and recommendations.

---

## 2. Resume Analysis

Uploaded resumes are parsed using PDFPlumber.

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

and calculates a relevance score.

Jobs with the highest similarity are recommended to the user.

---

## 4. AI Job Assistant

The assistant uses Gemini API to provide:

- Job explanations
- Skill-gap analysis
- Interview guidance
- Career recommendations
- Resume improvement suggestions

---

# ⚙️ Setup & Run Instructions

## Clone Repository

```bash
git clone https://github.com/yourusername/AI-Job-Board.git
```

```bash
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

# 📊 Data Processing Approach

The provided job dataset is processed through:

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

# 🔒 Security Considerations

- API keys are stored using environment variables.
- Sensitive credentials are excluded through `.gitignore`.
- No personal API keys are committed to GitHub.
- User-provided Gemini API keys are handled securely at runtime.

---

# ⚠ Known Limitations

### AI Response Variability

Gemini responses may vary slightly across executions.

### Dataset Dependency

Recommendations depend on the jobs available in the provided dataset.

### Resume Quality

Matching accuracy depends on the structure and quality of uploaded resumes.

### SQLite Scalability

SQLite is sufficient for a prototype but may not be ideal for large-scale production systems.

### API Rate Limits

Gemini API usage is subject to quota and rate limitations.

---

# 👩‍💻 Author

**Rutuja Santosh Waghmare**

Data Engineer | AI & Data Analytics Enthusiast

---

# 📜 License

This project is created for educational and demonstration purposes only.
It showcases AI-powered job search, resume analysis, job recommendations, and conversational assistant capabilities. Any job-related information displayed within the application is intended for learning and evaluation purposes and may not reflect real-time opportunities.