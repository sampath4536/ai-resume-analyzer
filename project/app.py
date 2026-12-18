import json
import streamlit as st
from pypdf import PdfReader
from analyzer import analyze

st.set_page_config(page_title='Resume Match Lab', page_icon='📄', layout='wide')
st.title('Resume Match Lab')
st.caption('Compare your own resume against a job description using explainable NLP. No external AI API required.')
with st.sidebar:
    st.header('How it works')
    st.write('1. Upload a text-based PDF or paste text.\n\n2. Add a job description.\n\n3. Review the match and skill gaps.')
    st.info('Text similarity is not a hiring probability or an actual ATS score. Use fictional data in public demos.')
left, right = st.columns(2)
with left:
    st.subheader('01 / Resume')
    pdf = st.file_uploader('Optional PDF (maximum 5 MB)', type=['pdf'])
    resume = st.text_area('Or paste resume text', height=230, placeholder='Python, SQL, Java...')
with right:
    st.subheader('02 / Target role')
    job = st.text_area('Paste job description', height=310, placeholder='We are looking for a developer with Python and SQL...')
if st.button('Analyze match', type='primary'):
    try:
        if pdf is not None:
            if pdf.size > 5*1024*1024:
                raise ValueError('PDF exceeds 5 MB.')
            reader = PdfReader(pdf)
            if reader.is_encrypted or len(reader.pages) > 25:
                raise ValueError('Use an unencrypted PDF with no more than 25 pages.')
            resume = '\n'.join(p.extract_text() or '' for p in reader.pages)
            if not resume.strip():
                raise ValueError('No text found. Paste text from your resume instead.')
        if len(resume) > 100000 or len(job) > 100000:
            raise ValueError('Each text input must be under 100,000 characters.')
        result = analyze(resume, job)
        st.session_state['result'] = result
    except Exception as exc:
        st.session_state.pop('result', None)
        st.error(f'Unable to analyze: {exc}')
if 'result' in st.session_state:
    r = st.session_state['result']
    st.divider()
    st.subheader('03 / Match report')
    a,b,c = st.columns(3)
    a.metric('Text similarity', f"{r['similarity']}%")
    b.metric('Skill coverage', 'N/A' if r['coverage'] is None else f"{r['coverage']}%")
    c.metric('Matched skills', len(r['matched']))
    a.progress(r['similarity']/100)
    x,y = st.columns(2)
    x.subheader('Skills found in both')
    x.write(', '.join(r['matched']) or 'None detected')
    y.subheader('Skills to review')
    y.write(', '.join(r['missing']) or 'None detected')
    st.subheader('Improvement suggestions')
    for tip in r['tips']:
        st.write('• ' + tip)
    st.download_button('Download report (JSON)', json.dumps(r, indent=2), 'resume-match.json', 'application/json')
