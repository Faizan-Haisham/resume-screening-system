import streamlit as st

st.set_page_config(page_title="Resume Screening System")

st.title("Resume Screening System")

st.header("Resume Category Prediction")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx", "txt"]
)

if uploaded_file:
    st.success("Resume uploaded successfully!")

st.divider()

st.header("Job Description Matching")

job_description = st.text_area(
    "Paste Job Description"
)

if st.button("Find Matching Candidates"):

    if job_description.strip():

        st.write("Top Matching Candidates")

        st.dataframe({
            "Category": [
                "INFORMATION-TECHNOLOGY",
                "ENGINEERING",
                "DESIGNER"
            ],
            "Match %": [
                92.5,
                89.1,
                84.3
            ]
        })

    else:
        st.warning("Please enter a job description.")
