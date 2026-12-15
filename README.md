# AI-Based Resume Screening System

An intelligent resume screening application developed using **Python, Artificial Intelligence, Natural Language Processing (NLP), and Streamlit**.

The system automates the initial resume screening process by analysing candidate resumes, identifying relevant skills, comparing them with job requirements, and ranking candidates based on their matching scores.

## Project Overview

Recruiters often receive hundreds of resumes for a single job opening. Manually reviewing each resume can be time-consuming.

The AI-Based Resume Screening System simplifies this process by automatically extracting information from resumes and evaluating candidates according to the job description.

It helps recruiters identify relevant candidates more efficiently through automated skill matching and resume similarity analysis.

## Key Features

- **Multiple Resume Upload:** Upload multiple resumes simultaneously.
- **Resume Parsing:** Extract candidate information and text from PDF, DOCX and TXT files.
- **Skill Extraction:** Identify technical skills from candidate resumes.
- **Job Description Analysis:** Extract required skills from job descriptions.
- **AI-Based Matching:** Calculate resume similarity using TF-IDF and Cosine Similarity.
- **Skill Gap Analysis:** Identify matching and missing skills.
- **Candidate Ranking:** Rank candidates according to their matching scores.
- **Interactive Dashboard:** Display candidate statistics and screening results.
- **Candidate Status:** Categorise candidates as Shortlisted, Under Review or Low Match.
- **Report Generation:** Download screening results in CSV format.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface and dashboard |
| Pandas | Data handling and analysis |
| Scikit-learn | TF-IDF and Cosine Similarity |
| NLP | Resume text analysis |
| PyPDF2 | PDF text extraction |
| python-docx | DOCX text extraction |
| Git & GitHub | Version control |

## Project Structure

```text
AI_Resume_Screening_Sys/
│
├── app.py
│
├── modules/
│   ├── resume_parser.py
│   ├── skill_extractor.py
│   └── resume_matcher.py
│
├── requirements.txt
│
├── README.md
│
└── venv/
```

## Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Kranti2315/AI-Resume-Screening_System.git
```

### 2. Navigate to the Project Folder

```bash
cd AI_Resume_Screening_System
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your default browser.

## How the System Works

1. The recruiter enters the job title and job description.
2. The recruiter uploads multiple candidate resumes.
3. The system extracts text from the uploaded resumes.
4. Candidate information such as name and email is identified.
5. Relevant skills are extracted from each resume.
6. Extracted skills are compared with the required job skills.
7. TF-IDF and Cosine Similarity are used for text similarity analysis.
8. The system calculates candidate matching scores.
9. Candidates are ranked according to their scores.
10. Screening results can be viewed and downloaded as a CSV report.

## Candidate Evaluation

The system evaluates candidates using:

- **Text Similarity:** Measures similarity between the resume content and job description.
- **Skill Matching:** Compares the candidate's skills with the required job skills.
- **Final Matching Score:** Combines the matching results to generate a candidate score.

### Candidate Categories

| Matching Score | Candidate Status |
|---|---|
| 70% and above | Shortlisted |
| 45% – 69% | Under Review |
| Below 45% | Low Match |

*These are the application's configured screening thresholds, not validated hiring standards.*

## User Interface

The application features a modern dashboard with an **Ice Silver, Deep Aubergine and Marigold** colour palette.

Main sections:

- Dashboard
- Resume Screening
- About Project

## Project Objectives

- To automate the initial resume screening process.
- To reduce manual effort in candidate evaluation.
- To extract relevant skills from resumes.
- To compare candidate profiles with job requirements.
- To rank candidates based on matching scores.
- To provide recruiters with an interactive screening dashboard.

## Future Enhancements

- Integration with advanced NLP models.
- Semantic resume matching using transformer models.
- Support for additional resume formats.
- Candidate profile management.
- Database integration for storing candidate records.
- Advanced analytics and recruitment reports.
- Improved skill extraction and contextual understanding.

## Disclaimer

This application is designed as an AI-assisted recruitment tool. Matching scores are indicators for decision support and should not be treated as final hiring decisions. Recruiters should manually review candidate qualifications and experience.

## Developed By

**Kranti Lohar**

AI-Based Resume Screening System

**Technology:** Python | Artificial Intelligence | NLP | Streamlit

---

If you find this project interesting, consider giving the repository a star!