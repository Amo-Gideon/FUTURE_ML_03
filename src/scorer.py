from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

def calculate_similarity(resume_text: str, job_text: str, vectorizer) -> float:
    resume_vec = vectorizer.transform([resume_text])
    job_vec = vectorizer.transform([job_text])
    return round(cosine_similarity(resume_vec, job_vec)[0][0], 3)

def skill_match_score(candidate_skills: list, required: list, preferred: list) -> float:
    """Weighted skill score: required = 2x, preferred = 1x"""
    req_match = len([s for s in candidate_skills if s in required])
    pref_match = len([s for s in candidate_skills if s in preferred])
    total = (len(required)*2) + len(preferred)
    if total == 0:
        return 0.0
    return round((req_match*2 + pref_match) / total, 3)

def final_fit_score(sim: float, skill: float, edu: int, exp: float) -> float:
    """Combined fit score (weights tuned for real hiring)"""
    exp_score = min(exp/10, 1)  # Cap at 10 years
    edu_score = edu/5
    return round((sim*0.4) + (skill*0.4) + (edu_score*0.1) + (exp_score*0.1), 3)

def get_skill_gaps(candidate_skills: list, required: list) -> list:
    return [s for s in required if s not in candidate_skills]