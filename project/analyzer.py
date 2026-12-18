"""Transparent, local resume-to-job text comparison."""
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS = ['Python', 'Java', 'JavaScript', 'TypeScript', 'C++', 'C#', 'HTML', 'CSS', 'React', 'Angular', 'Node.js', 'Spring Boot', 'Flask', 'Django', 'SQL', 'MySQL', 'PostgreSQL', 'SQLite', 'MongoDB', 'Git', 'GitHub', 'Linux', 'Windows', 'AWS', 'Azure', 'Docker', 'Kubernetes', 'REST API', 'Networking', 'TCP/IP', 'DNS', 'Excel', 'Power BI', 'Machine Learning', 'NLP', 'Data Analysis', 'Testing', 'Troubleshooting', 'Agile', 'Communication', 'Teamwork']

def extract_skills(text):
    return {s for s in SKILLS if re.search(r'(?<![\w+#])' + re.escape(s) + r'(?![\w+#])', text, re.I)}

def analyze(resume, job):
    if not resume.strip() or not job.strip():
        raise ValueError('Enter both resume text and a job description.')
    try:
        matrix = TfidfVectorizer(stop_words='english', ngram_range=(1,2)).fit_transform([resume, job])
        similarity = round(float(cosine_similarity(matrix[0], matrix[1])[0,0])*100, 1)
    except ValueError:
        similarity = 0.0
    have, requested = extract_skills(resume), extract_skills(job)
    matched, missing = sorted(have & requested), sorted(requested - have)
    coverage = round(100*len(matched)/len(requested), 1) if requested else None
    tips = ['Use concrete, truthful examples of the skills you already have.', 'Quantify project results where you can support the numbers.']
    if missing:
        tips.append('Review these job-description skills; add them only if you genuinely have experience, or make a learning plan.')
    if not requested:
        tips.append('No catalog skills found in the job description; inspect the requirements manually.')
    return {'similarity': similarity, 'coverage': coverage, 'matched': matched, 'missing': missing, 'resume_skills': sorted(have), 'tips': tips}
