import re

# Har skill ke saath uske alag-alag naam (aliases)
SKILLS = {
    "python": ["python"],
    "java": ["java"],
    "sql": ["sql", "mysql", "postgresql", "sqlite"],
    "networking": ["networking", "computer networks", "tcp/ip"],
    "dsa": ["dsa", "data structures", "algorithms"],
    "power bi": ["power bi", "powerbi"],
    "excel": ["excel", "advanced excel"],
    "tableau": ["tableau"],
    "pandas": ["pandas"],
    "numpy": ["numpy"],
    "matplotlib": ["matplotlib"],
    "scikit-learn": ["scikit-learn", "sklearn"],
    "machine learning": ["machine learning", "ml"],
    "deep learning": ["deep learning"],
    "data analysis": ["data analysis", "data analytics"],
    "data cleaning": ["data cleaning", "data cleansing"],
    "data visualization": ["data visualization", "data visualisation"],
    "statistics": ["statistics", "statistical"],
    "html": ["html"],
    "css": ["css"],
    "javascript": ["javascript"],
    "react": ["react", "reactjs"],
    "flask": ["flask"],
    "django": ["django"],
    "streamlit": ["streamlit"],
    "git": ["git", "github"],
    "spring boot": ["spring boot", "springboot"],
    "oop": ["oop", "oops", "object oriented", "object-oriented"],
    "mongodb": ["mongodb"],
    "rest api": ["rest api", "restful", "api"],
    "linux": ["linux"],
    "operating systems": ["operating system", "operating systems"],
    "dbms": ["dbms", "database management"],
}


def extract_skills(text):
    text = text.lower()
    found = []
    for skill, aliases in SKILLS.items():
        for alias in aliases:
            # \b ka matlab: poora word match ho (java, javascript mein na mile)
            if re.search(r"\b" + re.escape(alias) + r"\b", text):
                found.append(skill)
                break
    return sorted(found)