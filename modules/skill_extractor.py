import re

SKILLS = [
    "Python",
    "Java",
    "C",
    "C++",
    "JavaScript",
    "HTML",
    "CSS",
    "SQL",
    "MySQL",
    "MongoDB",
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "Data Science",
    "Data Analysis",
    "Data Visualization",
    "Pandas",
    "NumPy",
    "Matplotlib",
    "Seaborn",
    "Scikit-learn",
    "TensorFlow",
    "PyTorch",
    "NLP",
    "Natural Language Processing",
    "Flask",
    "Django",
    "Streamlit",
    "React",
    "Node.js",
    "Express.js",
    "Power BI",
    "Tableau",
    "Excel",
    "Git",
    "GitHub",
    "AWS",
    "Docker",
    "Linux",
    "Statistics",
    "R",
    "Hadoop",
    "Spark",
    "REST API"
]

def extract_skills(text):
    found_skills = []
    text_lower = text.lower()
    for skill in SKILLS:
        pattern = (
            r'(?<![a-z0-9])'
            + re.escape(skill.lower())
            + r'(?![a-z0-9])'
        )
        if re.search(pattern, text_lower):
            found_skills.append(skill)
    return sorted(set(found_skills))
def compare_skills(resume_skills, job_skills):
    matching_skills = [
        skill for skill in job_skills
        if skill in resume_skills
    ]
    missing_skills = [
        skill for skill in job_skills
        if skill not in resume_skills
    ]
    return matching_skills, missing_skills