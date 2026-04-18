# FUTURE_ML_03: AI-Powered Resume Screening & Candidate Ranking System
## Future Interns Machine Learning Internship | Task 03

---

### 🔍 Project Overview
This project implements an end-to-end NLP-driven resume screening system designed to automate candidate evaluation for recruiters. The system parses resumes (PDF/text), extracts key skills, matches candidates against job descriptions, and ranks applicants based on role fit — reducing manual work and making hiring more data-driven.

The tool addresses a critical pain point in recruitment: time-consuming manual resume screening. By leveraging NLP and machine learning, it streamlines the process, identifies top talent faster, and highlights skill gaps for each candidate.

### ✨ Key Features
- PDF Resume Parsing: Extract text from PDF resumes using PDFPlumber
- Text Preprocessing: Clean and normalize unstructured resume text (remove noise, stopwords, lemmatization)
- Advanced Skill Extraction: Use spaCy’s PhraseMatcher to identify technical/soft skills
- Job-Resume Matching: TF-IDF vectorization + cosine similarity for accurate fit scoring
- Weighted Scoring: Combine similarity, skill match, education, and experience for holistic ranking
- Skill Gap Analysis: Highlight missing required skills for each candidate
- Interactive UI: Streamlit dashboard for easy use by non-technical recruiters
- Downloadable Results: Export ranked candidates as CSV for record-keeping

### 🛠️ Tech Stack
#### Core Technologies
- Python 3.8+
- Streamlit (Interactive UI)
- Pandas (Data Processing)

#### NLP & Machine Learning
- spaCy (Skill Extraction, Text Processing)
- NLTK (Stopword Removal, Tokenization)
- Scikit-learn (TF-IDF, Cosine Similarity)

#### PDF Parsing
- PDFPlumber (Extract text from PDFs)

### 📊 Dataset
The project uses the **Kaggle Resume Dataset**, which includes text-based resumes across multiple job categories and a CSV file with resume metadata.

Dataset Link: [Kaggle Resume Dataset](https://www.kaggle.com/datasets/snehaanbhawal/resume-dataset)

*Note: The large "Resumes" folder is ignored via .gitignore to optimize GitHub upload size.*

### 🚀 How to Run
Follow these steps to run the system locally:

#### 1. Clone the Repository
```bash
git clone https://github.com/Amo-Gideon/FUTURE_ML_03.git
cd FUTURE_ML_03
