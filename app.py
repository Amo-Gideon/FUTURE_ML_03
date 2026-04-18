import streamlit as st
import pandas as pd
import os
from src.preprocess import full_preprocess, extract_education, extract_experience_years
from src.skill_extractor import extract_skills_nlp, SKILLS
from src.pdf_parser import load_all_pdfs, extract_text_from_pdf
from src.scorer import calculate_similarity, skill_match_score, final_fit_score, get_skill_gaps
from sklearn.feature_extraction.text import TfidfVectorizer

# PAGE CONFIG
st.set_page_config(page_title="Resume Screener", layout="wide")
st.title("📄 FUTURE_ML_03: AI Resume Screening & Ranking System")

# SIDEBAR
st.sidebar.header("Job Description")
job_text = st.sidebar.text_area("Paste Job Description", height=200)
required_skills = st.sidebar.multiselect("Required Skills", SKILLS)
preferred_skills = st.sidebar.multiselect("Preferred Skills", SKILLS)

# UPLOAD RESUMES
st.subheader("Upload Resumes (PDF) or Use Kaggle Dataset")
uploaded_files = st.file_uploader("Upload PDF Resumes", type="pdf", accept_multiple_files=True)
use_kaggle = st.checkbox("Use Kaggle resume.csv (data/raw/)")

# BUTTON
if st.button("🚀 Rank Candidates") and job_text and (uploaded_files or use_kaggle):
    with st.spinner("Processing..."):
        # LOAD DATA
        resumes = {}
        if uploaded_files:
            for f in uploaded_files:
                text = extract_text_from_pdf(f)
                resumes[f.name] = text
        if use_kaggle:
            try:
                df = pd.read_csv("data/raw/Resume.csv")
                for i, row in df.iterrows():
                    resumes[f"Candidate_{i+1}"] = row["Resume"]
            except:
                st.error("resume.csv not found in data/raw/")

        # PREPROCESS JOB
        job_clean = full_preprocess(job_text)
        job_skills = extract_skills_nlp(job_text)

        # TF-IDF
        all_texts = list(resumes.values()) + [job_clean]
        tfidf = TfidfVectorizer()
        tfidf.fit(all_texts)

        # PROCESS CANDIDATES
        results = []
        for name, text in resumes.items():
            clean = full_preprocess(text)
            skills = extract_skills_nlp(text)
            edu = extract_education(text)
            exp = extract_experience_years(text)
            sim = calculate_similarity(clean, job_clean, tfidf)
            skill_sc = skill_match_score(skills, required_skills, preferred_skills)
            fit = final_fit_score(sim, skill_sc, edu, exp)
            gaps = get_skill_gaps(skills, required_skills)

            results.append({
                "Candidate": name,
                "Fit Score": fit,
                "Similarity": sim,
                "Skill Match": skill_sc,
                "Education": edu,
                "Experience (Yrs)": round(exp,1),
                "Skills": ", ".join(skills[:8]),
                "Missing Required Skills": ", ".join(gaps) if gaps else "None"
            })

        # RANK
        res_df = pd.DataFrame(results)
        res_df = res_df.sort_values("Fit Score", ascending=False).reset_index(drop=True)
        res_df.insert(0, "Rank", range(1, len(res_df)+1))

        # SHOW RESULTS
        st.success("✅ Ranking Complete!")
        st.dataframe(res_df, use_container_width=True)

        # DOWNLOAD
        csv = res_df.to_csv(index=False)
        st.download_button("Download Results", csv, "ranked_candidates.csv", "text/csv")

        # TOP CANDIDATE
        st.subheader("🥇 Top Recommended Candidate")
        top = res_df.iloc[0]
        st.write(f"**Rank {top['Rank']} | {top['Candidate']}**")
        st.write(f"**Fit Score**: {top['Fit Score']}")
        st.write(f"**Missing Skills**: {top['Missing Required Skills']}")

else:
    st.info("👈 Enter job details and upload resumes to start")