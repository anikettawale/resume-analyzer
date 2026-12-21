import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import streamlit as st
import plotly.graph_objects as go
from utils.extractor import extract_resume_text
from utils.skills import extract_skills
from utils.matcher import text_similarity, missing_keywords
from utils.suggestions import missing_sections, generate_suggestions

st.set_page_config(page_title="Resume Analyzer", page_icon="📄")
st.title("📄 Resume Analyzer")

uploaded = st.file_uploader("Apna resume upload karo", type=["pdf", "docx"])
jd_text = st.text_area("Job Description yahan paste karo", height=200)

if st.button("Analyze karo 🚀"):
    if not uploaded or not jd_text.strip():
        st.warning("Resume upload karo aur JD bhi paste karo")
    else:
        resume_text = extract_resume_text(uploaded)

        # 1. Skill match
        resume_skills = set(extract_skills(resume_text))
        jd_skills = set(extract_skills(jd_text))
        matched = resume_skills & jd_skills
        missing = jd_skills - resume_skills

        # 2. Text similarity (TF-IDF)
        text_score = text_similarity(resume_text, jd_text)

        if jd_skills:
            skill_score = round(len(matched) / len(jd_skills) * 100)
        else:
            skill_score = text_score

        # 3. Overall score
        overall = round(0.6 * skill_score + 0.4 * text_score)

        # Gauge chart
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=overall,
            number={"suffix": "%"},
            title={"text": "Overall Match Score"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": "#2e7d32" if overall >= 70 else "#f9a825" if overall >= 40 else "#c62828"},
            },
        ))
        st.plotly_chart(fig, use_container_width=True)

        col1, col2 = st.columns(2)
        col1.metric("Skill Match", f"{skill_score}%")
        col2.metric("Text Similarity (TF-IDF)", f"{text_score}%")

        st.subheader("✅ Matched skills")
        st.write(", ".join(sorted(matched)) or "Koi nahi")

        st.subheader("❌ Missing skills")
        st.write(", ".join(sorted(missing)) or "Koi nahi, badhiya!")

        kw = missing_keywords(resume_text, jd_text)
        st.subheader("🔑 Missing keywords (JD se)")
        st.write(", ".join(kw) or "Koi nahi")

        secs = missing_sections(resume_text)
        st.subheader("💡 Suggestions")
        for tip in generate_suggestions(missing, kw, secs, overall):
            st.write("• " + tip)