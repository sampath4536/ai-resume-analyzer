# Resume Match Lab | NLP Resume Analyzer

A local, explainable resume review tool for job seekers. It compares a resume with a target job description using TF-IDF cosine similarity and a curated technical skill catalog.

## Features
- Text-based PDF extraction or manual text input
- Text similarity and job-skill coverage metrics
- Matched and missing skills with honest improvement suggestions
- Downloadable JSON report; no external API or database needed

## Run locally
Requires Python 3.10+ (3.11 recommended).

```bash
python -m venv .venv
```
Windows: `.venv\Scripts\activate.bat` (Command Prompt). macOS/Linux: `source .venv/bin/activate`.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Open the local URL printed by Streamlit (usually http://localhost:8501). Try the fictional examples in `demo.txt`.

## Architecture
`PDF / pasted text → preprocessing → TF-IDF + cosine similarity → skill comparison → dashboard / JSON`

`app.py` handles the UI and PDF extraction; `analyzer.py` handles comparison logic. Run `python -m unittest -v` to test the analyzer.

## Limitations and privacy
This is a keyword and statistical text-matching prototype, not a trained hiring model, ATS or employment decision tool. It does not infer ability or guarantee selection. The skill catalog is finite; scanned PDFs need manual text input. Resume text is processed in the app session and not intentionally written to disk by application code. Do not upload personal resumes to a publicly hosted demo or commit them to GitHub.

## Portfolio notes
Possible resume description after you run and customize this project: Implemented a Python NLP resume comparison dashboard with PDF parsing, TF-IDF similarity and explainable skill-gap reporting.

Add your own screenshot after running the app, and document your changes. Be ready to explain TF-IDF, cosine similarity and the difference between similarity and coverage.
