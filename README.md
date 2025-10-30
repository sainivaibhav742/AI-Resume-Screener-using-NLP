# 📄 AI Resume Screener using NLP

An intelligent Resume Screening App that uses Natural Language Processing (NLP) to automate the filtering, analysis, and ranking of candidate resumes based on job descriptions and key skills.

---

## 🛠️ Technologies Used

| Category             | Technologies / Libraries |
|----------------------|--------------------------|
| **Programming Language** | Python 3.x |
| **Web Framework**         | Flask |
| **NLP & Text Processing** | spaCy, scikit-learn |
| **Resume Parsing**        | pdfminer.six, python-docx |
| **Database**              | SQLAlchemy, SQLite |
| **Frontend**              | HTML5, CSS3, Jinja2 |
| **Utilities**             | Pandas, NumPy, os, shutil |

---

## 💡 Features

- 🧠 **Dynamic Keyword Extraction**: Automatically extracts relevant keywords from the job description using spaCy.
- 🏆 **Advanced Scoring with TF-IDF**: Calculates a cosine similarity score between the resume and the job description for a more accurate match.
- 💾 **Database Integration**: Stores all screening results in a SQLite database for persistence and later review.
- 📊 **Detailed Results Page**: Displays a detailed analysis of the screening result, including a score, status, and matched keywords.
- 📜 **Screening History**: Provides a history page to view all past screening results.
- 🧾 **PDF/Docx Resume Support**: Supports both PDF and DOCX resume formats.
- 💻 **Flask Web App UI**: A clean and modern user interface built with Flask and Jinja2.

---
