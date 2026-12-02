import streamlit as st
from src.resume_processor import extract_text_from_pdf
from src.resume_analyzer import analyze_resume

st.set_page_config(
    page_title="AI Interview Coach",
    page_icon="🎯",
    layout="centered"
)


if "analysis_started" not in st.session_state:
    st.session_state.analysis_started = False
if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""

if "analysis" not in st.session_state:
    st.session_state.analysis = None

st.title("🎯 AI Interview Coach")

st.subheader("Prepare smarter. Interview better.")

st.write(
    "Improve your resume and practice interviews "
    "tailored to your target role."
)

st.divider()

st.header("Candidate Setup")

resume = st.file_uploader(
    "Upload your resume",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste the job description",
    height=250,
    placeholder="Paste the job description here..."
)

if st.button("Analyze My Resume", type="primary"):
    st.session_state.analysis = None
    st.session_state.analysis_started = False
    st.session_state.resume_text = ""

    if resume is None:
        st.warning("Please upload your resume.")

    elif not job_description.strip():
        st.warning("Please enter the job description.")

    else:
        pdf_bytes = resume.getvalue()

        try:
            extracted_text = extract_text_from_pdf(pdf_bytes)
        except ValueError as e:
            st.error(str(e))
            st.stop()

        if not extracted_text.strip():
            st.warning("No text could be extracted from the uploaded PDF.")
        else:
            st.session_state.resume_text = extracted_text
            st.session_state.analysis_started = True
            st.success("Resume text extracted successfully!")
            try:
                with st.spinner("Analyzing your resume..."):
                    st.session_state.analysis = analyze_resume(
                        st.session_state.resume_text,
                        job_description
                    )

            except Exception:
                st.error(
                    "Something went wrong while analyzing your resume. "
                    "Please try again."
                )

if st.session_state.analysis_started:
    st.header("Extracted Resume Text")
    st.text_area(
        "Resume content",
        st.session_state.resume_text,
        height=400
    )

if st.session_state.analysis is not None:
    analysis = st.session_state.analysis

    st.header("Resume Analysis")

    overview, skills, recommendations = st.tabs([
        "Overview",
        "Skills",
        "Recommendations"
    ])

    with overview:
        st.metric("Match Score", f"{analysis.match_score}/100")

        st.subheader("Summary")
        st.write(analysis.summary)

    with skills:
        st.subheader("Strengths")
        for item in analysis.strengths:
            st.write(f"- {item}")

        st.subheader("Matching Skills")
        for item in analysis.matching_skills:
            st.write(f"- {item}")

        st.subheader("Missing Skills")
        for item in analysis.missing_skills:
            st.write(f"- {item}")

    with recommendations:
        st.subheader("Improvements")
        for item in analysis.improvements:
            st.write(f"- {item}")

        st.subheader("Interview Preparation Topics")
        for item in analysis.interview_topics:
            st.write(f"- {item}")