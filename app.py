import streamlit as st
from resume_parser import extract_text_from_pdf
from skill_extractor import extract_skills
from job_matcher import calculate_match
from missing_skills import find_missing_skills

st.title("Resume Screening & Job Match System")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste Job Description"
)

if uploaded_file:

    resume_text = extract_text_from_pdf(
        uploaded_file
    )

    skills = extract_skills(
        resume_text
    )

    st.subheader(
        "Detected Skills"
    )

    if skills:

        for skill in skills:
            st.success(skill)

    else:

        st.warning(
            "No matching skills found"
        )

    # Only run if a job description exists
    if job_description:

        score = calculate_match(
            resume_text,
            job_description
        )

        st.subheader(
            "Match Score"
        )

        st.info(
            f"{score:.2f}% Match"
        )

        # Missing skills calculation
        missing = find_missing_skills(
            skills,
            job_description
        )

        st.subheader(
            "Missing Skills"
        )

        if missing:

            for skill in missing:
                st.warning(skill)

        else:

            st.success(
                "No missing skills found"
            )