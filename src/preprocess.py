import re
import spacy
from nltk.corpus import stopwords
import nltk

nltk.download('stopwords', quiet=True)
nlp = spacy.load("en_core_web_sm")
stop_words = set(stopwords.words('english'))

def clean_text(text: str) -> str:
    if not isinstance(text, str):
        return ""
    
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    text = re.sub(r'\S+@\S+', '', text)
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text.lower()

def lemmatize_remove_stopwords(text: str) -> str:
    doc = nlp(text)
    tokens = [token.lemma_ for token in doc if not token.is_stop and not token.is_punct and len(token) > 1]
    return ' '.join(tokens)

def full_preprocess(text: str) -> str:
    cleaned = clean_text(text)
    return lemmatize_remove_stopwords(cleaned)

def extract_education(text: str) -> int:
    """Score education (1-5)"""
    text = text.lower()
    degrees = ['bachelor', 'master', 'phd', 'btech', 'mtech', 'graduate', 'postgraduate']
    score = 0
    for degree in degrees:
        if degree in text:
            score +=1
    return min(score,5)

def extract_experience_years(text: str) -> float:
    """Estimate years of experience"""
    text = text.lower()
    pattern = re.compile(r'(\d+(?:\.\d+)?)\+?\s*year')
    matches = pattern.findall(text)
    if matches:
        return float(matches[0])
    return 0.0