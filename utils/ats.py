import re
from utils.suggestions import SECTIONS

EMAIL = r"[\w.+-]+@[\w-]+\.[\w.-]+"
PHONE = r"(?:\+91[\s-]?)?[6-9]\d{9}"
IMPACT = (
    r"\d+(?:\.\d+)?\s?(?:%|\+|x\b|k\b)"
    r"|\b\d{2,}\s+(?:users|records|rows|projects|models|datasets|students|customers)"
)

WEIGHTS = {"Sections": 35, "Contact info": 25, "Length": 20, "Impact (numbers)": 20}


def section_score(text):
    t = text.lower()
    found = sum(1 for kws in SECTIONS.values() if any(k in t for k in kws))
    return round(found / len(SECTIONS) * 100)


def contact_score(text):
    t = text.lower()
    checks = [
        re.search(EMAIL, t) is not None,
        re.search(PHONE, text) is not None,
        "linkedin.com" in t,
        "github.com" in t,
    ]
    return sum(checks) * 25


def length_score(text):
    words = len(text.split())
    if 250 <= words <= 700:
        return 100
    if 150 <= words < 250 or 700 < words <= 900:
        return 70
    return 40


def impact_score(text):
    count = len(re.findall(IMPACT, text.lower()))
    return min(100, count * 25)


def ats_breakdown(text):
    return {
        "Sections": section_score(text),
        "Contact info": contact_score(text),
        "Length": length_score(text),
        "Impact (numbers)": impact_score(text),
    }


def quality_score(breakdown):
    total = sum(breakdown[k] * w for k, w in WEIGHTS.items())
    return round(total / sum(WEIGHTS.values()))


def quality_tips(breakdown, word_count):
    tips = []
    if breakdown["Sections"] < 100:
        tips.append("Resume mein saare standard sections rakho (Summary, Education, Skills, Projects, Experience, Certifications).")
    if breakdown["Contact info"] < 100:
        tips.append("Email, phone, LinkedIn aur GitHub link, sab top pe daalo. (PDF mein hyperlink kabhi text ke roop mein nahi padhe jaate, toh poora URL likho.)")
    if breakdown["Length"] < 100:
        if word_count < 250:
            tips.append("Resume kaafi chhota hai. Projects aur internship ke 2-3 bullet points aur likho.")
        else:
            tips.append("Resume bahut lamba hai. Fresher ke liye 1 page best hai.")
    if breakdown["Impact (numbers)"] < 100:
        tips.append("Bullet points mein numbers daalo, jaise 'accuracy 92%' ya '5000+ rows clean ki'.")
    return tips