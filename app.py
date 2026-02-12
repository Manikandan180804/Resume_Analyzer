import streamlit as st
import pandas as pd
import spacy
from utils import extract_text_from_pdf, extract_text_from_docx, clean_text, preprocess_with_spacy, calculate_scores, extract_skills

# Page configuration
st.set_page_config(page_title="AI Resume Scanner", page_icon="📄", layout="wide")

# Professional Enterprise UI Styling
# Professional Enterprise UI Styling
CSS_STYLING = """
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
    .stApp { background-color: #fcfcfd; color: #1a1c21; font-family: 'Plus Jakarta Sans', sans-serif; }
    .block-container { padding-top: 3rem !important; max-width: 1100px !important; }
    .enterprise-card { background: white; border: 1px solid #e2e8f0; border-radius: 12px; padding: 1.5rem; box-shadow: 0 1px 3px rgba(0,0,0,0.05); margin-bottom: 2rem; }
    h1 { font-size: 2.25rem !important; font-weight: 700 !important; color: #0f172a !important; letter-spacing: -0.02em !important; }
    .subtitle { color: #64748b; font-size: 1.1rem; margin-bottom: 2rem; }
    .stTextArea textarea { border: 1px solid #e2e8f0 !important; border-radius: 8px !important; }
    .stButton>button { background-color: #2563eb !important; color: white !important; border-radius: 8px !important; font-weight: 600 !important; }
    .info-row { background: white; border: 1px solid #f1f5f9; border-radius: 10px; padding: 1.25rem; margin-bottom: 1rem; border-left: 4px solid #2563eb; }
    .stProgress > div > div > div > div { background-color: #2563eb !important; }
    [data-testid="stMetricValue"] { color: #2563eb !important; font-weight: 700 !important; }
    [data-testid="stSidebar"] { background-color: #f8fafc !important; border-right: 1px solid #e2e8f0 !important; }
</style>
"""
st.markdown(CSS_STYLING, unsafe_allow_html=True)

@st.cache_resource
def load_nlp():
    try:
        return spacy.load("en_core_web_sm")
    except:
        # Fallback if model not found
        return None

nlp = load_nlp()

# Sidebar for better organization
with st.sidebar:
    st.markdown("## ⚙️ App Settings")
    st.info("Current Model: **spaCy en_core_web_sm**")
    st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
    st.markdown("### 🛠️ How it works")
    st.write("1. **NLP Extraction**: Text is pulled from PDF/DOCX.")
    st.write("2. **Preprocessing**: Lemmatization & Stopword removal.")
    st.write("3. **Vectorization**: TF-IDF scoring.")
    st.write("4. **Ranking**: Cosine Similarity calculation.")
    st.markdown('<div class="custom-divider"></div>', unsafe_allow_html=True)
    st.success("App Status: **Online & Ready**")

def main():
    # Hero Title & Subtitle
    st.markdown('<h1>AI Resume Intelligence</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">An enterprise-grade platform for automated talent screening and resume optimization.</p>', unsafe_allow_html=True)
    
    if nlp is None:
        st.error("SpaCy model 'en_core_web_sm' not found. Please wait until the installation is complete.")
        return

    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown('<div class="enterprise-card">', unsafe_allow_html=True)
        st.subheader("💼 Job Specification")
        jd_method = st.radio("Input Method", ["Paste Text", "Upload File"], horizontal=True)
        
        jd_text = ""
        if jd_method == "Paste Text":
            jd_text = st.text_area("Paste the job description here...", height=250)
        else:
            jd_file = st.file_uploader("Upload Document (PDF/DOCX)", type=["pdf", "docx"], key="jd_upload")
            if jd_file:
                if jd_file.name.endswith('.pdf'):
                    jd_text = extract_text_from_pdf(jd_file)
                else:
                    jd_text = extract_text_from_docx(jd_file)
                st.info("JD successfully parsed.")
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="enterprise-card">', unsafe_allow_html=True)
        st.subheader("📂 Candidate Pool")
        uploaded_files = st.file_uploader("Select Resumes (PDF/DOCX)", type=["pdf", "docx"], accept_multiple_files=True, key="resume_upload")
        st.markdown('</div>', unsafe_allow_html=True)

    if st.button("Execute Analysis & Rank Pool"):
        if not jd_text:
            st.warning("Please provide a job description.")
        elif not uploaded_files:
            st.warning("Please upload at least one resume.")
        else:
            with st.spinner("Analyzing resumes..."):
                processed_resumes = []
                resume_names = []
                
                # Preprocess Job Description
                clean_jd = clean_text(jd_text)
                jd_skills = extract_skills(jd_text)
                processed_jd = preprocess_with_spacy(clean_jd, nlp)

                candidate_data = []

                for uploaded_file in uploaded_files:
                    try:
                        if uploaded_file.name.endswith('.pdf'):
                            text = extract_text_from_pdf(uploaded_file)
                        elif uploaded_file.name.endswith('.docx'):
                            text = extract_text_from_docx(uploaded_file)
                        else:
                            continue
                        
                        clean_resume = clean_text(text)
                        processed_resumes.append(preprocess_with_spacy(clean_resume, nlp))
                        
                        # Extract skills from original text
                        resume_skills = extract_skills(text)
                        matching_skills = [s for s in resume_skills if s in jd_skills]
                        missing_skills = [s for s in jd_skills if s not in resume_skills]
                        
                        candidate_data.append({
                            "name": uploaded_file.name,
                            "skills": resume_skills,
                            "matching_skills": matching_skills,
                            "missing_skills": missing_skills
                        })
                    except Exception as e:
                        st.error(f"Error processing {uploaded_file.name}: {e}")

                if processed_resumes:
                    scores = calculate_scores(processed_resumes, processed_jd)
                    
                    for i in range(len(candidate_data)):
                        candidate_data[i]["score"] = scores[i]
                    
                    # Sort candidates
                    candidate_data = sorted(candidate_data, key=lambda x: x["score"], reverse=True)

                    st.success("Ranking Complete!")
                    
                    # Display results
                    st.markdown('### 📊 Candidate Ranking Report')
                    
                    for cand in candidate_data:
                        st.markdown('<div class="info-row">', unsafe_allow_html=True)
                        c1, c2 = st.columns([3, 1])
                        with c1:
                            st.write(f"#### {cand['name']}")
                            st.progress(max(0, min(int(cand['score']), 100)) / 100)
                            
                            # Matching Skills
                            if cand['matching_skills']:
                                st.markdown(f"**Key Matches:** {', '.join(cand['matching_skills'])}")
                            
                            # Expansion for Analysis
                            if cand['score'] < 98:
                                with st.expander("🛠️ Optimization Strategy"):
                                    sa, sb = st.columns(2)
                                    with sa:
                                        st.write("**Identified Expertise**")
                                        st.write(", ".join(cand['matching_skills']) if cand['matching_skills'] else "None recorded")
                                    with sb:
                                        st.write("**Gap Analysis**")
                                        st.write(", ".join(cand['missing_skills']) if cand['missing_skills'] else "All criteria met")

                                    st.markdown("**Targeted Professional Summary (AI Generated)**")
                                    summary_text = f"Accomplished professional with a track record in {', '.join(cand['matching_skills'][:3]) if cand['matching_skills'] else 'core industry competencies'}. "
                                    if cand['missing_skills']:
                                        summary_text += f"Dedicated to further advancing expertise in {', '.join(cand['missing_skills'][:2])} to deliver high-impact enterprise solutions."
                                    st.info(summary_text)

                                    st.markdown("**Strategic Improvement Keywords**")
                                    if cand['missing_skills']:
                                        skills_badges = " ".join([f"**{s.upper()}**" for s in cand['missing_skills']])
                                        st.markdown(skills_badges)
                        
                        with c2:
                            st.metric("Compatibility", f"{cand['score']:.1f}%")
                        
                        st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()
