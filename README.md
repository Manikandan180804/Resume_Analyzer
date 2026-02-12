# AI Resume Scanner & Candidate Ranker

A powerful NLP-based resume screening tool that automatically parses resumes, matches them with job descriptions, and ranks candidates based on relevance.

## 🚀 Features
- **Multi-Format Support**: Parse PDF and DOCX resumes.
- **NLP Processing**: Uses spaCy for intelligent text preprocessing (lemmatization, stop-word removal).
- **Ranking System**: Employs TF-IDF and Cosine Similarity to calculate match scores.
- **Skill Extraction**: Automatically extracts matching and missing skills.
- **Modern UI**: Built with Streamlit for a fast and interactive experience.

## 🛠️ Stack
- **Python**: Core logic.
- **NLP**: spaCy (`en_core_web_sm`).
- **Matching**: Scikit-Learn (TF-IDF, Cosine Similarity).
- **Frontend**: Streamlit.
- **File Parsing**: PyMuPDF (PDF), python-docx (DOCX).

## 🏃 Getting Started

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   python -m spacy download en_core_web_sm
   ```

2. **Run the App**:
   ```bash
   streamlit run app.py
   ```

3. **Usage**:
   - Paste the Job Description in the text area.
   - Upload multiple resume files (PDF or DOCX).
   - Click **Rank Candidates** to see the results.
