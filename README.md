# 🚀 AI-Powered Resume Screening & Candidate Ranking System  
### *Future Interns ML Internship – Task 03*

---

## 🧠 Overview

Recruitment today is overwhelmed by **volume, bias, and inefficiency**. This project presents a **production-ready, NLP-driven resume screening system** that automates candidate evaluation and ranking.

The system processes resumes (PDF/text), extracts structured insights, evaluates candidates against job descriptions, and generates **interpretable rankings with skill gap analysis**—turning manual screening into a **data-driven pipeline**.

---

## 🎯 Objectives

- Automate resume screening at scale  
- Improve candidate-job matching accuracy  
- Provide explainable ranking results  
- Identify skill gaps for better hiring decisions  

---

## ✨ Key Features

- 📄 **PDF Resume Parsing** – Extract text using PDFPlumber  
- 🧹 **Text Preprocessing** – Cleaning, tokenization, lemmatization  
- 🧩 **Skill Extraction** – spaCy PhraseMatcher for technical + soft skills  
- 🎯 **Job Matching** – TF-IDF + cosine similarity  
- ⚖️ **Weighted Scoring** – Multi-factor ranking system  
- 🔍 **Skill Gap Analysis** – Missing skills per candidate  
- 🖥️ **Streamlit UI** – Interactive dashboard for recruiters  
- 📥 **CSV Export** – Download ranked candidates  

---

## 🏗️ System Architecture

```
Job Description
       ↓
Resume (PDF/Text) → Preprocessing → Skill Extraction
       ↓
TF-IDF Vectorization + Cosine Similarity
       ↓
Weighted Scoring Engine
       ↓
Ranking + Skill Gap Analysis
       ↓
Streamlit Dashboard
```

---

## 🛠️ Tech Stack

### Core
- Python 3.8+
- Pandas
- Streamlit

### NLP & ML
- spaCy
- NLTK
- Scikit-learn

### PDF Processing
- PDFPlumber

---

## 📊 Dataset

- **Kaggle Resume Dataset**  
https://www.kaggle.com/datasets/snehaanbhawal/resume-dataset  

---

## 🚀 Getting Started

### 1. Clone the Repository
```
git clone https://github.com/Amo-Gideon/FUTURE_ML_03.git
cd FUTURE_ML_03
```

### 2. Install Dependencies
```
pip install -r requirements.txt
python -m spacy download en_core_web_sm
```

### 3. Run the App
```
streamlit run app.py
```

---

## 🧪 How to Use

1. Paste job description  
2. Select required skills  
3. Upload resumes (PDF) or use dataset  
4. Click **"Rank Candidates"**  
5. View rankings and skill gaps  

---

## 📈 Outputs

- 🏆 Ranked candidates with scores  
- 🧠 Extracted skills  
- ⚠️ Skill gaps  
- 📊 Downloadable CSV  
- 🌟 Top candidate highlight  

---

## 📸 Demo Screenshots

### 1. Job Description Setup
![Job Description Setup](demo/02_job_desc_setup.png)

### 2. Uploading Resumes
![Uploading Resumes](demo/03_upload_resumes.png)

### 3. Ranking Results
![Ranking Results](demo/05_results_table.png)

### 4. Top Candidate Recommendation
![Top Candidate](demo/06_top_candidate.png)

---

## 👨‍💻 Author

**Appau Gideon Kofi Amo**  
MSc Software Engineering (AI/ML), USTC  

---

## 🔗 Links

- GitHub: https://github.com/Amo-Gideon/FUTURE_ML_03  
- Dataset: https://www.kaggle.com/datasets/snehaanbhawal/resume-dataset  

---

## ⭐ Final Note

This project demonstrates the ability to build a **practical, scalable AI system** that bridges machine learning and real-world applications.
