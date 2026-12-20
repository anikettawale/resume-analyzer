import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import streamlit as st
import plotly.graph_objects as go
from utils.extractor import extract_resume_text
from utils.skills import extract_skills

st.set_page_config(page_title="Resume Analyzer", page_icon="📄")
st.title("📄 Resume Analyzer")

uploaded = st.file_uploader("Apna resume upload karo", type=["pdf", "docx"])
jd_text = st.text_area("Job Description yahan paste karo", height=200)

if st.button("Analyze karo 🚀"):
    if not uploaded or not jd_text.strip():
        st.warning("Resume upload karo aur JD bhi paste karo")
    else:
        resume_text = extract_resume_text(uploaded)

        resume_skills = set(extract_skills(resume_text))
        jd_skills = set(extract_skills(jd_text))

        matched = resume_skills & jd_skills
        missing = jd_skills - resume_skills

        if not jd_skills:
            st.info("JD mein koi known skill nahi mili")
        else:
            score = round(len(matched) / len(jd_skills) * 100)

            # Gauge chart
            fig = go.Figure(go.Indicator(
                mode="gauge+number",
                value=score,
                number={"suffix": "%"},
                title={"text": "Match Score"},
                gauge={
                    "axis": {"range": [0, 100]},
                    "bar": {"color": "#2e7d32" if score >= 70 else "#f9a825" if score >= 40 else "#c62828"},
                },
            ))
            st.plotly_chart(fig, use_container_width=True)

            col1, col2 = st.columns(2)
            col1.metric("Matched skills", len(matched))
            col2.metric("Missing skills", len(missing))

            st.subheader("✅ Matched skills")
            st.write(", ".join(sorted(matched)) or "Koi nahi")

            st.subheader("❌ Missing skills")
            st.write(", ".join(sorted(missing)) or "Koi nahi, badhiya!")