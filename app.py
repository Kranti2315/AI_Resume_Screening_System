import streamlit as st
import pandas as pd

from modules.resume_parser import (
    extract_text,
    extract_email,
    extract_name
)

from modules.skill_extractor import (
    extract_skills,
    compare_skills
)

from modules.resume_matcher import (
    calculate_final_score
)

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.main {
    background-color: #f5f7fb;
}

.stButton>button {
    background-color: #2563eb;
    color: white;
    border-radius: 8px;
    height: 45px;
    font-weight: bold;
    border: none;
}

.stButton>button:hover {
    background-color: #1d4ed8;
    color: white;
}

.metric-card {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

st.sidebar.title("📄 Resume AI")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Resume Screening",
        "About Project"
    ]
)

st.sidebar.markdown("---")

st.sidebar.info(
    "AI-Based Resume Screening System\n\n"
    "Python | NLP | Machine Learning"
)

# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.title("📊 AI Resume Screening Dashboard")

    st.write(
        "Welcome! Analyse and rank candidates "
        "using Artificial Intelligence."
    )

    st.markdown("---")

    if "results" not in st.session_state:
        st.session_state.results = []

    results = st.session_state.results

    total = len(results)

    shortlisted = len([
        r for r in results
        if r["Score"] >= 70
    ])

    average = (
        round(
            sum(r["Score"] for r in results) / total,
            2
        )
        if total else 0
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Candidates",
        total
    )

    col2.metric(
        "Shortlisted Candidates",
        shortlisted
    )

    col3.metric(
        "Average Match Score",
        f"{average}%"
    )

    st.markdown("---")

    st.subheader("Recent Screening Results")

    if results:

        df = pd.DataFrame(results)

        st.dataframe(
            df[[
                "Name",
                "Email",
                "Score",
                "Status"
            ]],
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info(
            "No screening results available. "
            "Go to Resume Screening to start."
        )

# ---------------- RESUME SCREENING ----------------

elif page == "Resume Screening":

    st.title("🔍 AI Resume Screening")

    st.write(
        "Upload resumes and enter the job requirements "
        "to analyse candidate suitability."
    )

    st.markdown("---")

    st.subheader("1. Job Information")

    job_title = st.text_input(
        "Enter Job Title",
        placeholder="Example: Python Developer"
    )

    job_description = st.text_area(
        "Enter Job Description",
        height=180,
        placeholder=(
            "Enter required skills, qualifications, "
            "responsibilities and job requirements..."
        )
    )

    st.markdown("---")

    st.subheader("2. Upload Candidate Resumes")

    uploaded_files = st.file_uploader(
        "Upload PDF, DOCX or TXT resumes",
        type=["pdf", "docx", "txt"],
        accept_multiple_files=True
    )

    st.markdown("---")

    if st.button(
        "🚀 Start AI Screening",
        use_container_width=True
    ):

        if not job_title.strip():
            st.error("Please enter a job title.")

        elif not job_description.strip():
            st.error("Please enter a job description.")

        elif not uploaded_files:
            st.error("Please upload at least one resume.")

        else:

            job_skills = extract_skills(
                job_description
            )

            if not job_skills:
                st.warning(
                    "No recognised skills found in the "
                    "job description. Add technical skills "
                    "for meaningful skill matching."
                )

            screening_results = []

            progress = st.progress(0)

            status_text = st.empty()

            for index, file in enumerate(uploaded_files):

                status_text.write(
                    f"Analysing {file.name}..."
                )

                resume_text = extract_text(file)

                if not resume_text.strip():

                    st.warning(
                        f"Could not extract text from {file.name}. "
                        "Check whether the file is scanned or empty."
                    )

                    progress.progress(
                        (index + 1) / len(uploaded_files)
                    )

                    continue

                candidate_name = extract_name(
                    resume_text,
                    file.name
                )

                candidate_email = extract_email(
                    resume_text
                )

                resume_skills = extract_skills(
                    resume_text
                )

                matching_skills, missing_skills = compare_skills(
                    resume_skills,
                    job_skills
                )

                final_score, text_score, skill_score = (
                    calculate_final_score(
                        resume_text,
                        job_description,
                        resume_skills,
                        job_skills
                    )
                )

                if final_score >= 70:
                    candidate_status = "Shortlisted"

                elif final_score >= 45:
                    candidate_status = "Under Review"

                else:
                    candidate_status = "Low Match"

                screening_results.append({

                    "Name": candidate_name,

                    "Email": candidate_email,

                    "Resume": file.name,

                    "Score": final_score,

                    "Text Similarity": text_score,

                    "Skill Match": skill_score,

                    "Matching Skills": ", ".join(
                        matching_skills
                    ),

                    "Missing Skills": ", ".join(
                        missing_skills
                    ),

                    "All Skills": ", ".join(
                        resume_skills
                    ),

                    "Status": candidate_status

                })

                progress.progress(
                    (index + 1) / len(uploaded_files)
                )

            status_text.empty()

            if screening_results:

                screening_results.sort(
                    key=lambda x: x["Score"],
                    reverse=True
                )

                st.session_state.results = screening_results

                st.session_state.job_title = job_title

                st.success(
                    "Resume screening completed successfully!"
                )

            else:

                st.error(
                    "No readable resumes were found."
                )

    # DISPLAY RESULTS

    if st.session_state.get("results"):

        st.markdown("---")

        st.subheader("3. Candidate Ranking")

        results = st.session_state.results

        df = pd.DataFrame(results)

        st.dataframe(
            df[[
                "Name",
                "Email",
                "Score",
                "Text Similarity",
                "Skill Match",
                "Status"
            ]],
            use_container_width=True,
            hide_index=True
        )

        st.markdown("---")

        st.subheader("4. Candidate Score Analysis")

        chart_data = pd.DataFrame({
            "Candidate": [r["Name"] for r in results],
            "Matching Score": [r["Score"] for r in results]
        })

        st.bar_chart(
            chart_data.set_index("Candidate")
        )

        st.markdown("---")

        st.subheader("5. Detailed Candidate Analysis")

        for index, candidate in enumerate(results):

            with st.expander(
                f"{index + 1}. {candidate['Name']} "
                f"— {candidate['Score']}%"
            ):

                col1, col2 = st.columns(2)

                col1.metric(
                    "Matching Score",
                    f"{candidate['Score']}%"
                )

                col2.metric(
                    "Skill Match",
                    f"{candidate['Skill Match']}%"
                )

                st.write(
                    "**Email:**",
                    candidate["Email"]
                )

                st.write(
                    "**Matching Skills:**"
                )

                if candidate["Matching Skills"]:
                    st.success(
                        candidate["Matching Skills"]
                    )
                else:
                    st.write("No matching skills detected.")

                st.write(
                    "**Missing Skills:**"
                )

                if candidate["Missing Skills"]:
                    st.warning(
                        candidate["Missing Skills"]
                    )
                else:
                    st.success("No missing listed skills.")

                st.write(
                    "**All Detected Skills:**",
                    candidate["All Skills"]
                )

                st.write(
                    "**Screening Status:**",
                    candidate["Status"]
                )

        st.markdown("---")

        st.subheader("6. Download Screening Report")

        csv_data = df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="⬇ Download CSV Report",
            data=csv_data,
            file_name="resume_screening_report.csv",
            mime="text/csv",
            use_container_width=True
        )

# ---------------- ABOUT PROJECT ----------------

elif page == "About Project":

    st.title("ℹ️ About AI Resume Screening System")

    st.write("""
    The AI-Based Resume Screening System is a Python-based
    application designed to analyse and rank candidate
    resumes according to job requirements.

    The system uses Natural Language Processing and
    Machine Learning techniques to extract information
    from resumes and calculate similarity scores.
    """)

    st.subheader("Main Features")

    st.markdown("""
    - Multiple resume uploads.
    - PDF, DOCX and TXT support.
    - Automatic skill extraction.
    - TF-IDF text analysis.
    - Cosine similarity calculation.
    - Candidate ranking.
    - Missing skill identification.
    - Downloadable screening reports.
    """)

    st.subheader("Technologies Used")

    st.write("""
    Python, Streamlit, Pandas, Scikit-learn,
    PyPDF2, python-docx and Natural Language Processing.
    """)

    st.info(
        "This application provides decision-support scores. "
        "Final hiring decisions must involve human review."
    )