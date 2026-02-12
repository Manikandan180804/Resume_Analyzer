import fitz  # PyMuPDF
import docx
import re
import spacy
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Expanded skills database
SKILLS_DB = [
    # Languages
    "python", "java", "javascript", "c++", "ruby", "php", "swift", "kotlin", "go", "rust", "typescript", "c#", "scala", "r", "perl",
    # Frontend
    "html", "css", "react", "angular", "vue", "next.js", "svelte", "jquery", "bootstrap", "tailwind", "sass", "less",
    # Backend
    "node.js", "express", "django", "flask", "fastapi", "spring boot", "laravel", "asp.net", "nest.js",
    # Databases
    "sql", "postgresql", "mongodb", "redis", "elasticsearch", "cassandra", "mysql", "mariadb", "sqlite", "oracle", "dynamodb",
    # Cloud & DevOps
    "aws", "azure", "gcp", "docker", "kubernetes", "terraform", "ansible", "jenkins", "git", "github", "gitlab", "bitbucket", "linux", "unix", "nginx", "apache",
    # Data Science & AI
    "machine learning", "deep learning", "nlp", "computer vision", "tensorflow", "pytorch", "scikit-learn", "keras", "opencv",
    "pandas", "numpy", "matplotlib", "seaborn", "tableau", "power bi", "data analysis", "big data", "hadoop", "spark",
    # Mobile
    "flutter", "react native", "ios", "android", "xamarin", "ionic",
    # Software Engineering & Others
    "agile", "scrum", "project management", "sdlc", "testing", "qa", "unit testing", "integration testing", "ci/cd",
    "rest api", "graphql", "microservices", "serverless", "security", "cybersecurity", "blockchain",
    # Soft Skills
    "leadership", "communication", "teamwork", "problem solving", "critical thinking", "creativity", "time management", "adaptability"
]

def extract_text_from_pdf(file):
    """Extracts text from a PDF file object."""
    text = ""
    with fitz.open(stream=file.read(), filetype="pdf") as doc:
        for page in doc:
            text += page.get_text()
    return text

def extract_text_from_docx(file):
    """Extracts text from a DOCX file object."""
    doc = docx.Document(file)
    full_text = []
    for para in doc.paragraphs:
        full_text.append(para.text)
    return "\n".join(full_text)

def clean_text(text):
    """Basic cleaning: remove special characters, extra spaces, and lowercase."""
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    return text.lower().strip()

def preprocess_with_spacy(text, nlp):
    """Tokenize, remove stop words, and lemmatize."""
    doc = nlp(text)
    tokens = [token.lemma_ for token in doc if not token.is_stop and not token.is_punct and token.pos_ in ["NOUN", "PROPN", "VERB", "ADJ"]]
    return " ".join(tokens)

def calculate_scores(resumes, job_description):
    """Calculate similarity scores using TF-IDF and Cosine Similarity."""
    if not resumes or not job_description:
        return []

    corpus = [job_description] + resumes
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(corpus)
    
    # Calculate cosine similarity between JD (index 0) and all resumes (index 1 onwards)
    similarities = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:])[0]
    
    return similarities * 100 # Convert to percentage

def extract_skills(text):
    """Extract skills from text based on a predefined database."""
    text = text.lower()
    found_skills = set()
    for skill in SKILLS_DB:
        if re.search(r'\b' + re.escape(skill) + r'\b', text):
            found_skills.add(skill)
    return list(found_skills)
