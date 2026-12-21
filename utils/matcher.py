import re
from sklearn.feature_extraction.text import TfidfVectorizer, ENGLISH_STOP_WORDS
from sklearn.metrics.pairwise import cosine_similarity

EXTRA_STOP = {"gen", "etc", "using", "work", "working", "experience", "ability", "strong", "good"}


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
        if (
            jd_vec[i] > 0
            and resume_vec[i] == 0
            and len(word) > 2
            and not word.isdigit()
            and word not in EXTRA_STOP
        ):
            result.append((word, jd_vec[i]))

    result.sort(key=lambda x: x[1], reverse=True)
    return [word for word, _ in result[:top_n]]


def _tokens(text):
    words = re.findall(r"[a-z][a-z0-9+#]{2,}", clean_text(text))
    return {w for w in words if w not in ENGLISH_STOP_WORDS and w not in EXTRA_STOP}


def keyword_coverage(resume_text, jd_text):
    """JD ke kitne important words resume mein hain (0-100)"""
    jd_words = _tokens(jd_text)
    if not jd_words:
        return 0
    return round(len(jd_words & _tokens(resume_text)) / len(jd_words) * 100)