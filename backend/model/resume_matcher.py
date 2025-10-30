import docx2txt
import fitz  # PyMuPDF
import os
import spacy
from collections import Counter
from sklearn.feature_extraction.text import TfidfVectorizer

# Load English tokenizer, tagger, parser, NER, and word vectors
nlp = spacy.load("en_core_web_sm")

# No longer needed - will be dynamically extracted
# TARGET_KEYWORDS = [...]

def extract_text_from_pdf(file_path):
    text = ""
    with fitz.open(file_path) as pdf:
        for page in pdf:
            text += page.get_text()
    return text

def extract_keywords(text):
    doc = nlp(text)
    keywords = [
        token.text
        for token in doc
        if not token.is_stop and not token.is_punct and token.pos_ in ["NOUN", "PROPN", "ADJ"]
    ]
    return list(set(keywords))

def calculate_score(text, job_description):
    documents = [text, job_description]

    # Create a TF-IDF vectorizer
    tfidf_vectorizer = TfidfVectorizer(stop_words='english')

    # Fit and transform the documents
    tfidf_matrix = tfidf_vectorizer.fit_transform(documents)

    # Calculate cosine similarity
    # The first document is the resume, the second is the job description
    cosine_sim = (tfidf_matrix * tfidf_matrix.T).A[0, 1]

    score = round(cosine_sim * 100, 2)

    # For matched keywords, we can still use the keyword extraction method
    jd_keywords = extract_keywords(job_description)
    resume_keywords = extract_keywords(text)
    matched_keywords = list(set(jd_keywords) & set(resume_keywords))

    return score, matched_keywords

def match_resume(file_path, job_description):
    ext = os.path.splitext(file_path)[1].lower()

    if ext == '.docx':
        text = docx2txt.process(file_path)
    elif ext == '.pdf':
        text = extract_text_from_pdf(file_path)
    else:
        raise ValueError("Unsupported file format")

    score, matched_keywords = calculate_score(text, job_description)

    status = "Strong Match" if score >= 70 else "Moderate Match" if score >= 40 else "Needs Improvement"

    return {
        "file_name": os.path.basename(file_path),
        "score": score,
        "status": status,
        "keywords_matched": matched_keywords,
        "preview": text[:500]
    }
