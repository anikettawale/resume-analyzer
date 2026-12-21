# 📄 Resume Analyzer

🔗 **Live Demo:** https://TUMHARA-APP-NAAM.streamlit.app

Upload your resume, paste a job description, and get a match score with matched and missing skills.

## Features
- Extracts text from PDF and DOCX resumes
- Detects skills from a predefined skill list (with aliases)
- Match score with a gauge chart
- Shows matched and missing skills

## Tech Stack
Python, Streamlit, pdfplumber, python-docx, Plotly

## Run Locally
```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

## Future Improvements
- TF-IDF + cosine similarity for full-text matching
- Improvement suggestions for the resume