import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9+#.\s]", " ", text)
    return text


def text_similarity(resume_text, jd_text):
    """Poore resume aur JD ka TF-IDF + cosine similarity (0-100)"""
    docs = [clean_text(resume_text), clean_text(jd_text)]
    try:
        vec = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
        tfidf = vec.fit_transform(docs)
        score = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]
        return round(score * 100)
    except ValueError:
        return 0


def missing_keywords(resume_text, jd_text, top_n=10):
    """JD ke important words jo resume mein nahi hain"""
    docs = [clean_text(resume_text), clean_text(jd_text)]
    try:
        vec = TfidfVectorizer(stop_words="english")
        tfidf = vec.fit_transform(docs)
    except ValueError:
        return []

    words = vec.get_feature_names_out()
    resume_vec = tfidf[0].toarray()[0]
    jd_vec = tfidf[1].toarray()[0]

    result = []
    for i, word in enumerate(words):
        if jd_vec[i] > 0 and resume_vec[i] == 0 and len(word) > 2 and not word.isdigit():
            result.append((word, jd_vec[i]))

    result.sort(key=lambda x: x[1], reverse=True)
    return [word for word, _ in result[:top_n]]