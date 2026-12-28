# 📄 Resume Analyzer

🔗 **Live Demo:** https://TUMHARA-APP-NAAM.streamlit.app

Upload your resume, pick a target role or paste a job description, and get a match score, skill gaps, resume quality score and improvement tips.

![Resume Analyzer](screenshot.png)

## Features
- Extracts text from PDF and DOCX resumes
- Skill detection from a 150+ skill database with aliases
- Match score against a pasted job description or a predefined role (Data Analyst, Java Developer, Python Developer, Web Developer, Data Scientist)
- Keyword coverage and missing keywords from the job description
- Resume quality (ATS-friendly) score: sections, contact info, length and impact numbers
- Improvement suggestions
- Per-session analysis history saved in SQLite, with a score trend chart (scores only, resume text is never stored)

## Tech Stack
Python, Streamlit, pdfplumber, python-docx, scikit-learn, Plotly, SQLite

## Run Locally
```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

## Future Improvements
- PDF report download
- Hosted database for permanent history
- Semantic matching using embeddings