import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import streamlit as st
import plotly.graph_objects as go
from utils.extractor import extract_resume_text
from utils.skills import extract_skills
from utils.matcher import keyword_coverage, missing_keywords
from utils.suggestions import missing_sections, generate_suggestions
from utils.roles import ROLES

st.set_page_config(page_title="Resume Analyzer", page_icon="📄")
st.title("📄 Resume Analyzer")

uploaded = st.file_uploader("Apna resume upload karo", type=["pdf", "docx"])

role = st.selectbox(
    "Target role chuno (JD nahi hai toh ye use hoga)",
    ["Custom (sirf JD use karo)"] + list(ROLES.keys()),
)

jd_text = st.text_area(
    "Job Description paste karo (role chuna hai toh optional)", height=200
)

if st.button("Analyze karo 🚀"):
    use_role = role in ROLES
    has_jd = bool(jd_text.strip())

    if not uploaded:
        st.warning("Pehle resume upload karo")
    elif not has_jd and not use_role:
        st.warning("JD paste karo, ya upar se koi role chuno")
    else:
        resume_text = extract_resume_text(uploaded)
        resume_skills = set(extract_skills(resume_text))

        # JD ho toh JD priority, warna role ki skills
        if has_jd:
            jd_skills = set(extract_skills(jd_text))
            source = "Job Description"
        else:
            jd_skills = set(ROLES[role])
            source = f"{role} role"

        matched = resume_skills & jd_skills
        missing = jd_skills - resume_skills

        if jd_skills:
            skill_score = round(len(matched) / len(jd_skills) * 100)
        else:
            skill_score = 0

        # Keyword coverage sirf tab, jab JD ho
        if has_jd:
            text_score = keyword_coverage(resume_text, jd_text)
            overall = round(0.6 * skill_score + 0.4 * text_score)
            kw = missing_keywords(resume_text, jd_text)
        else:
            text_score = None
            overall = skill_score
            kw = []

        st.caption(f"Comparison ka source: {source}")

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
        if text_score is not None:
            col2.metric("Keyword Coverage", f"{text_score}%")

        st.subheader("✅ Matched skills")
        st.write(", ".join(sorted(matched)) or "Koi nahi")

        st.subheader("❌ Missing skills")
        st.write(", ".join(sorted(missing)) or "Koi nahi, badhiya!")

        if has_jd:
            st.subheader("🔑 Missing keywords (JD se)")
            st.write(", ".join(kw) or "Koi nahi")

        secs = missing_sections(resume_text)
        st.subheader("💡 Suggestions")
        for tip in generate_suggestions(missing, kw, secs, overall):
            st.write("• " + tip)