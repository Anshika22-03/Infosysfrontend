import streamlit as st

st.set_page_config(
    page_title="AI Recruitment & Talent Management Copilot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Recruitment & Talent Management Copilot")
st.write("An AI-powered platform to simplify hiring, resume screening, and talent management.")

st.markdown("---")

menu = st.sidebar.selectbox(
    "Choose Module",
    [
        "Home",
        "Resume Screening",
        "Candidate Ranking",
        "Interview Questions",
        "Skill Gap Analysis"
    ]
)

# ---------------- HOME ----------------
if menu == "Home":

    st.header("Welcome")

    st.write("""
This application helps HR teams automate the recruitment process using Artificial Intelligence.
It can screen resumes, rank candidates, generate interview questions, and identify skill gaps.
""")

    col1, col2, col3 = st.columns(3)

    col1.metric("Applications", "120")
    col2.metric("Shortlisted", "35")
    col3.metric("Interviews", "18")

# ---------------- RESUME SCREENING ----------------
elif menu == "Resume Screening":

    st.header("Resume Screening")

    resume = st.file_uploader(
        "Upload Resume",
        type=["pdf", "docx"]
    )

    jd = st.text_area("Paste Job Description")

    if st.button("Analyze Resume"):

        st.success("Resume analyzed successfully!")

        st.write("### Match Score")
        st.progress(80)
        st.write("**80% Match**")

        st.write("### Skills Found")
        st.write("- Python")
        st.write("- SQL")
        st.write("- Machine Learning")
        st.write("- Communication")

# ---------------- RANKING ----------------
elif menu == "Candidate Ranking":

    st.header("Candidate Ranking")

    candidates = {
        "Candidate": ["Anshika", "Rahul", "Priya", "Aman"],
        "Score": [95, 90, 87, 82]
    }

    st.table(candidates)

# ---------------- INTERVIEW ----------------
elif menu == "Interview Questions":

    st.header("AI Interview Questions")

    role = st.selectbox(
        "Select Job Role",
        ["Python Developer", "Java Developer", "Data Scientist"]
    )

    if st.button("Generate Questions"):

        st.write("### Sample Questions")

        st.write("1. Explain OOP concepts.")
        st.write("2. What is SQL JOIN?")
        st.write("3. Difference between List and Tuple.")
        st.write("4. Explain Machine Learning.")
        st.write("5. Tell us about your projects.")

# ---------------- SKILL GAP ----------------
elif menu == "Skill Gap Analysis":

    st.header("Skill Gap Analysis")

    st.write("Current Skills")

    st.success("""
Python

SQL

Git

Communication
""")

    st.write("Recommended Skills")

    st.info("""
Docker

AWS

System Design

Cloud Computing
""")