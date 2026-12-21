SECTIONS = {
    "Summary": ["summary", "objective", "profile"],
    "Education": ["education"],
    "Skills": ["skills"],
    "Projects": ["project"],
    "Experience / Internship": ["experience", "internship"],
    "Certifications": ["certification", "certificate"],
}


def missing_sections(resume_text):
    text = resume_text.lower()
    missing = []
    for section, keywords in SECTIONS.items():
        if not any(k in text for k in keywords):
            missing.append(section)
    return missing


def generate_suggestions(missing_skills, missing_kw, missing_secs, overall_score):
    tips = []

    if missing_skills:
        tips.append(
            "Agar ye skills tumhe aati hain, toh resume ke Skills section mein add karo: "
            + ", ".join(sorted(missing_skills))
            + ". Agar nahi aati, toh inhe seekhne ka plan banao."
        )

    if missing_kw:
        tips.append(
            "JD ke ye keywords resume mein nahi hain: "
            + ", ".join(missing_kw[:8])
            + ". Jahan sach ho, wahan inhe projects ya summary mein naturally use karo."
        )

    if missing_secs:
        tips.append("Resume mein ye sections add karo: " + ", ".join(missing_secs) + ".")

    if overall_score < 40:
        tips.append("Score kam hai. Is JD ke hisaab se resume ka Summary aur Projects section customize karo.")
    elif overall_score < 70:
        tips.append("Score theek hai. Missing skills aur keywords add karoge toh 70%+ ja sakta hai.")
    else:
        tips.append("Badhiya match hai! Ab resume ko 1 page mein neat rakhna aur achievements numbers ke saath likhna.")

    return tips