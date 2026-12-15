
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


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Resume AI | Smart Recruitment",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# CUSTOM CSS - JET BLACK / CERULEAN BLUE / NEON ROSE
# =====================================================

st.markdown("""
<style>

/* MAIN BACKGROUND */

.stApp {
    background: #0A0A0A;
    color: #F5F7FF;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #080808 0%,
        #111827 100%
    );
    border-right: 1px solid #2A9DF4;
}

[data-testid="stSidebar"] * {
    color: #F5F7FF !important;
}

[data-testid="stSidebar"] label {
    font-weight: 600;
}

/* HEADINGS */

h1 {
    color: #2A9DF4 !important;
    font-weight: 800 !important;
}

h2, h3 {
    color: #FF2E88 !important;
    font-weight: 700 !important;
}

/* GENERAL TEXT */

p, label {
    color: #D1D5DB;
}

/* METRIC CARDS */

[data-testid="stMetric"] {
    background: #171717;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #2A9DF4;
    box-shadow: 0 0 12px rgba(42,157,244,0.12);
}

[data-testid="stMetricLabel"] {
    color: #B9C4D5 !important;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #2A9DF4 !important;
    font-weight: 800;
}

/* BUTTONS */

.stButton > button {
    background: linear-gradient(
        90deg,
        #2A9DF4,
        #FF2E88
    );
    color: white !important;
    border: none;
    border-radius: 10px;
    height: 45px;
    font-weight: 700;
    transition: 0.3s;
}

.stButton > button:hover {
    box-shadow: 0 0 18px rgba(255,46,136,0.45);
    transform: translateY(-2px);
}

/* DOWNLOAD BUTTON */

.stDownloadButton > button {
    background: #2A9DF4;
    color: white !important;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    height: 45px;
}

.stDownloadButton > button:hover {
    background: #FF2E88;
    box-shadow: 0 0 15px rgba(255,46,136,0.4);
}

/* TEXT INPUTS */

.stTextInput input,
.stTextArea textarea {
    background: #171717 !important;
    color: white !important;
    border: 1px solid #2A9DF4 !important;
    border-radius: 10px !important;
}

.stTextInput input:focus,
.stTextArea textarea:focus {
    border: 1px solid #FF2E88 !important;
    box-shadow: 0 0 8px rgba(255,46,136,0.3);
}

/* FILE UPLOADER */

[data-testid="stFileUploader"] {
    background: #171717;
    border: 2px dashed #2A9DF4;
    border-radius: 15px;
    padding: 15px;
}

/* EXPANDERS */

[data-testid="stExpander"] {
    background: #171717;
    border: 1px solid #2A9DF4;
    border-radius: 12px;
    margin-bottom: 10px;
}

/* TABLES */

[data-testid="stDataFrame"] {
    background: #171717;
    border: 1px solid #2A9DF4;
    border-radius: 12px;
}

/* DIVIDERS */

hr {
    border-color: #303B4B;
}

/* PROGRESS BAR */

.stProgress > div > div > div > div {
    background: #FF2E88;
}

/* ALERTS */

[data-testid="stAlert"] {
    border-radius: 10px;
}

/* SELECT BOX */

.stSelectbox div[data-baseweb="select"] > div {
    background: #171717;
    color: white;
    border-color: #2A9DF4;
}

/* CHECKBOX */

.stCheckbox label {
    color: #F5F7FF !important;
}

/* LINKS */

a {
    color: #2A9DF4 !important;
}

/* SCROLLBAR */

::-webkit-scrollbar {
    width: 8px;
}

::-webkit-scrollbar-track {
    background: #0A0A0A;
}

::-webkit-scrollbar-thumb {
    background: #2A9DF4;
    border-radius: 10px;
}

::-webkit-scrollbar-thumb:hover {
    background: #FF2E88;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# SESSION STATE
# =====================================================

if "results" not in st.session_state:
    st.session_state.results = []

if "job_title" not in st.session_state:
    st.session_state.job_title = ""


# SIDEBAR

with st.sidebar:

    st.markdown(
        """
        <div style="text-align:center; padding:15px 0;">
            <div style="font-size:48px;">📄</div>
            <h2 style="color:white !important;">
                Resume AI
            </h2>
            <p style="color:#D9DDFE !important;">
                Smart Recruitment System
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("---")

    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard",
            "Resume Screening",
            "About Project"
        ]
    )

    st.markdown("---")

    st.markdown(
        """
        <div style="
            background:rgba(255,255,255,0.12);
            padding:15px;
            border-radius:12px;
        ">
            <p style="color:white !important;
            font-weight:bold;">
                AI-Powered Screening
            </p>
            <p style="color:#E0E5FF !important;
            font-size:13px;">
                Python | NLP | Machine Learning
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    st.caption("Developed using Python and Streamlit")


# DASHBOARD PAGE

if page == "Dashboard":

    st.markdown(
        """
        <div style="
            background:linear-gradient(
                100deg,#354B9C,#7955D9
            );
            padding:30px;
            border-radius:18px;
            margin-bottom:25px;
        ">
            <h1 style="
                color:white !important;
                font-size:30px;
                margin:0;
            ">
                AI Resume Screening Dashboard
            </h1>
            <p style="
                color:#E7E9FF !important;
                margin-top:10px;
            ">
                Analyse, evaluate and rank candidates
                intelligently using Artificial Intelligence.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    results = st.session_state.results

    total = len(results)

    shortlisted = len([
        r for r in results
        if r["Status"] == "Shortlisted"
    ])

    average = (
        round(
            sum(r["Score"] for r in results) / total,
            2
        )
        if total else 0
    )

    # Dashboard Metrics

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "👥 Total Candidates",
            total
        )

    with col2:
        st.metric(
            "Shortlisted Candidates",
            shortlisted
        )

    with col3:
        st.metric(
            "Average Match Score",
            f"{average}%"
        )

    st.markdown("---")

    # Recent Results

    st.subheader("Recent Screening Results")

    if results:

        df = pd.DataFrame(results)

        display_df = df[
            [
                "Name",
                "Email",
                "Score",
                "Status"
            ]
        ]

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

        # Candidate Chart

        st.markdown("---")

        st.subheader("Candidate Performance")

        chart_data = pd.DataFrame({
            "Candidate": [
                r["Name"] for r in results
            ],
            "Matching Score": [
                r["Score"] for r in results
            ]
        })

        st.bar_chart(
            chart_data.set_index("Candidate"),
            color="#536DFE"
        )

    else:

        st.info(
            "No candidates screened yet. "
            "Go to Resume Screening to get started."
        )

        st.markdown(
            """
            <div style="
                background:white;
                padding:35px;
                border-radius:16px;
                text-align:center;
                border:1px solid #E5EAF5;
            ">
                <div style="font-size:55px;">📂</div>
                <h3 style="color:#354B91;">
                    Your Dashboard is Ready!
                </h3>
                <p>
                    Upload candidate resumes to view
                    screening statistics and results.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

# RESUME SCREENING PAGE

elif page == "Resume Screening":

    st.markdown(
        """
        <div style="
            background:linear-gradient(
                100deg,#354B9C,#7955D9
            );
            padding:25px;
            border-radius:16px;
            margin-bottom:25px;
        ">
            <h1 style="color:white !important;">
                Resume Screening
            </h1>
            <p style="color:#E7E9FF !important;">
                Upload resumes and discover the best
                matching candidates for your job role.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # JOB DETAILS

    st.markdown("### 💼 1. Job Information")

    job_title = st.text_input(
        "Job Title",
        placeholder="Example: Python Data Scientist"
    )

    job_description = st.text_area(
        "Job Description",
        height=160,
        placeholder=(
            "Enter job responsibilities, required "
            "technical skills, qualifications..."
        )
    )

    st.markdown("---")

    # RESUME UPLOAD

    st.markdown("### 📁 2. Upload Candidate Resumes")

    uploaded_files = st.file_uploader(
        "Choose candidate resumes",
        type=["pdf", "docx", "txt"],
        accept_multiple_files=True,
        help="You can upload multiple resumes together."
    )

    if uploaded_files:

        st.success(
            f"✅ {len(uploaded_files)} resume(s) selected."
        )

    st.markdown("---")

    # SCREENING BUTTON

    if st.button(
        "🚀 Start AI Resume Screening",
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
                    "No recognised skills found. "
                    "Please include technical skills "
                    "in the job description."
                )

            screening_results = []

            progress = st.progress(0)

            status_text = st.empty()

            for index, file in enumerate(uploaded_files):

                status_text.write(
                    f"🔄 Analysing {file.name}..."
                )

                resume_text = extract_text(file)

                if not resume_text.strip():

                    st.warning(
                        f"Unable to extract text from {file.name}."
                    )

                    progress.progress(
                        (index + 1) / len(uploaded_files)
                    )

                    continue

                # Candidate Information

                candidate_name = extract_name(
                    resume_text,
                    file.name
                )

                candidate_email = extract_email(
                    resume_text
                )

                # Skill Extraction

                resume_skills = extract_skills(
                    resume_text
                )

                matching_skills, missing_skills = (
                    compare_skills(
                        resume_skills,
                        job_skills
                    )
                )

                # AI Matching Score

                final_score, text_score, skill_score = (
                    calculate_final_score(
                        resume_text,
                        job_description,
                        resume_skills,
                        job_skills
                    )
                )

                # Candidate Status

                if final_score >= 70:

                    candidate_status = "Shortlisted"

                elif final_score >= 45:

                    candidate_status = "Under Review"

                else:

                    candidate_status = "Low Match"

                # Store Results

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

            progress.empty()

            if screening_results:

                screening_results.sort(
                    key=lambda x: x["Score"],
                    reverse=True
                )

                st.session_state.results = screening_results

                st.session_state.job_title = job_title

                st.success(
                    "🎉 Resume screening completed successfully!"
                )

            else:

                st.error(
                    "No readable resumes found. "
                    "Please check your uploaded files."
                )

    # =================================================
    # DISPLAY SCREENING RESULTS
    # =================================================

    if st.session_state.results:

        results = st.session_state.results

        st.markdown("---")

        st.markdown("### 🏆 3. Candidate Ranking")

        st.caption(
            f"Job Role: {st.session_state.job_title}"
        )

        # Summary Metrics

        col1, col2, col3 = st.columns(3)

        total = len(results)

        shortlisted = len([
            r for r in results
            if r["Status"] == "Shortlisted"
        ])

        average = round(
            sum(r["Score"] for r in results) / total,
            2
        )

        col1.metric(
            "Total Candidates",
            total
        )

        col2.metric(
            "Shortlisted",
            shortlisted
        )

        col3.metric(
            "Average Score",
            f"{average}%"
        )

        st.markdown("---")

        # Ranking Table

        df = pd.DataFrame(results)

        st.dataframe(
            df[
                [
                    "Name",
                    "Email",
                    "Score",
                    "Text Similarity",
                    "Skill Match",
                    "Status"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

        st.markdown("---")

        # Performance Chart

        st.markdown("### 📊 4. Candidate Score Analysis")

        chart_data = pd.DataFrame({

            "Candidate": [
                r["Name"] for r in results
            ],

            "Matching Score": [
                r["Score"] for r in results
            ]

        })

        st.bar_chart(
            chart_data.set_index("Candidate"),
            color="#7955D9"
        )

        st.markdown("---")

        # Detailed Candidate Analysis

        st.markdown("### 🔎 5. Detailed Candidate Analysis")

        for index, candidate in enumerate(results):

            with st.expander(
                f"👤 {index + 1}. "
                f"{candidate['Name']} "
                f"— {candidate['Score']}%"
            ):

                col1, col2 = st.columns(2)

                with col1:

                    st.metric(
                        "AI Matching Score",
                        f"{candidate['Score']}%"
                    )

                with col2:

                    st.metric(
                        "Skill Match",
                        f"{candidate['Skill Match']}%"
                    )

                st.write(
                    "**📧 Email:**",
                    candidate["Email"]
                )

                st.write(
                    "**📄 Resume:**",
                    candidate["Resume"]
                )

                st.markdown("#### 🟢 Matching Skills")

                if candidate["Matching Skills"]:

                    st.success(
                        candidate["Matching Skills"]
                    )

                else:

                    st.info(
                        "No matching skills detected."
                    )

                st.markdown("#### 🟠 Missing Skills")

                if candidate["Missing Skills"]:

                    st.warning(
                        candidate["Missing Skills"]
                    )

                else:

                    st.success(
                        "All required listed skills detected!"
                    )

                st.markdown("#### 🔵 All Detected Skills")

                st.write(
                    candidate["All Skills"]
                )

                st.markdown("#### 📌 Screening Status")

                if candidate["Status"] == "Shortlisted":

                    st.success(candidate["Status"])

                elif candidate["Status"] == "Under Review":

                    st.warning(candidate["Status"])

                else:

                    st.error(candidate["Status"])

        st.markdown("---")

        # DOWNLOAD REPORT

        st.markdown("### 📥 6. Download Screening Report")

        csv_data = df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="⬇ Download Candidate Report (CSV)",
            data=csv_data,
            file_name="AI_Resume_Screening_Report.csv",
            mime="text/csv",
            use_container_width=True
        )

        st.caption(
            "Note: AI matching scores are decision-support "
            "indicators. Recruiters should review resumes "
            "before making hiring decisions."
        )


# =====================================================
# ABOUT PROJECT PAGE
# =====================================================

elif page == "About Project":

    st.markdown(
        """
        <div style="
            background:linear-gradient(
                100deg,#354B9C,#7955D9
            );
            padding:25px;
            border-radius:16px;
        ">
            <h1 style="color:white !important;">
                ℹ️ About Resume AI
            </h1>
            <p style="color:#E7E9FF !important;">
                Intelligent recruitment powered by
                Python, NLP and Machine Learning.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("### 🎯 Project Objective")

    st.write("""
    The AI-Based Resume Screening System is designed
    to automate the initial resume screening process.

    It analyses candidate resumes, extracts relevant
    skills, compares them with job requirements and
    ranks candidates according to their matching scores.

    The application helps recruiters reduce manual
    screening effort and organise candidate information.
    """)

    st.markdown("---")

    st.markdown("### ✨ Key Features")

    col1, col2 = st.columns(2)

    with col1:

        st.info("""
        📁 **Multiple Resume Upload**

        Upload PDF, DOCX and TXT resumes.
        """)

        st.success("""
        🧠 **AI Resume Matching**

        Calculate text similarity using TF-IDF
        and Cosine Similarity.
        """)

        st.warning("""
        🔍 **Skill Gap Analysis**

        Identify matching and missing skills.
        """)

    with col2:

        st.success("""
        🏆 **Candidate Ranking**

        Rank candidates based on their
        calculated matching scores.
        """)

        st.info("""
        📊 **Analytics Dashboard**

        View candidate statistics and
        matching score charts.
        """)

        st.warning("""
        📥 **Download Reports**

        Export candidate screening results
        into CSV format.
        """)

    st.markdown("---")

    st.markdown("### 🛠 Technology Stack")

    technologies = [
        "Python",
        "Streamlit",
        "Pandas",
        "Scikit-learn",
        "PyPDF2",
        "python-docx",
        "Natural Language Processing",
        "TF-IDF",
        "Cosine Similarity"
    ]

    st.write(" | ".join(technologies))

    st.markdown("---")

    st.markdown("### ⚙️ How It Works")

    st.write("""
    1. Recruiter enters the job description.
    2. Multiple candidate resumes are uploaded.
    3. Resume text is extracted.
    4. Skills are identified using keyword extraction.
    5. TF-IDF and Cosine Similarity calculate text similarity.
    6. Matching scores are calculated.
    7. Candidates are ranked for recruiter review.
    """)

    st.markdown("---")

    st.markdown(
        """
        <div style="
            background:linear-gradient(
                100deg,#354B9C,#7955D9
            );
            padding:20px;
            border-radius:14px;
            text-align:center;
        ">
            <h3 style="color:white !important;">
                📄 Resume AI
            </h3>
            <p style="color:#E7E9FF !important;">
                Smart Recruitment | AI-Powered Resume Screening
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
