import spacy
from spacy.matcher import PhraseMatcher

nlp = spacy.load("en_core_web_sm")
matcher = PhraseMatcher(nlp.vocab, attr="LOWER")

# COMPREHENSIVE SKILL LIST (REAL RECRUITER SKILLS)
SKILLS = [
    "python", "java", "sql", "machine learning", "deep learning", "data analysis",
    "statistics", "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch",
    "tableau", "power bi", "docker", "kubernetes", "aws", "git", "excel",
    "data visualization", "nlp", "neural networks", "big data", "spark",
    "hadoop", "flask", "django", "api", "testing", "devops", "cloud",
    "data mining", "predictive modeling", "artificial intelligence"
]

# Add skills to matcher
patterns = [nlp.make_doc(skill) for skill in SKILLS]
matcher.add("SKILLS", patterns)

def extract_skills_nlp(text: str) -> list:
    """Advanced skill extraction using spaCy PhraseMatcher"""
    doc = nlp(text)
    matches = matcher(doc)
    skills = list(set([doc[start:end].text.lower() for _, start, end in matches]))
    return skills