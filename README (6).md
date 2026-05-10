# 🎓 AcademicAI — Lecturer Platform

A complete AI-powered academic tools platform for university lecturers.
Upload any PDF → get 6 powerful tools instantly.

## 🛠️ 6 Tools in One App

| Tool | Description |
|------|-------------|
| 📊 **Lecture Slides** | PPTX with formulas, examples, calculations, tables |
| ❓ **MCQ Generator** | Multiple choice with answers & detailed explanations |
| 📝 **Exam Paper** | Full exam with sections, marks, mark scheme |
| 📋 **Smart Summary** | Key concepts, terms, formulas, mind map |
| 🃏 **Flashcards** | Interactive study cards with flip & shuffle |
| 💬 **AI Tutor Chat** | Ask anything about your document |

## Files (just 3 needed)
- `app.py` — full platform
- `requirements.txt` — only streamlit + requests
- `README.md`

## Get FREE Gemini API key
1. Go to https://aistudio.google.com/app/apikey
2. Sign in with Google → Create API Key → Copy & paste into app

## Deploy on Streamlit Cloud
1. Upload app.py + requirements.txt + README.md to GitHub
2. share.streamlit.io → New app → your repo → main file: app.py → Deploy

## Zero dependency issues
- No python-pptx, no Node.js, no packages.txt needed
- PPTX built with Python built-in zipfile + xml
- Works on Python 3.14, 3.13, 3.12 — any version
