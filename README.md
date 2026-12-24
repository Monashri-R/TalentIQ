
# TalentIQ – AI-Powered Resume Screener and Candidate Matcher

## Project Overview

TalentIQ is a web-based resume screening application designed to analyse candidate resumes and compare their qualifications with job descriptions.

The application helps identify matching skills, missing skills and an overall resume match score.

## Main Features

- Upload resumes in PDF and DOCX formats.
- Extract text from uploaded resumes.
- Analyse job descriptions.
- Identify matching skills.
- Identify missing skills.
- Calculate resume match percentage.
- Display candidate screening results.
- Responsive interface for mobile, tablet and desktop.

## Technologies Used

### Frontend
- HTML5
- CSS3
- JavaScript
- Bootstrap (only if added later)

### Backend
- Python
- Flask

### Libraries
- PyMuPDF
- python-docx
- pytest

## Project Structure

AI_RESUME_SCREENER/
│
├── app/
│   ├── templates/
│   ├── static/
│   ├── extractor.py
│   ├── matcher.py
│   ├── routes.py
│   └── suggestions.py
│
├── tests/
├── uploads/
├── sample_resumes/
├── config.py
├── run.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md

## Installation

1. Create and activate a Python virtual environment.
2. Install the required packages:

   pip install -r requirements.txt

3. Start the application:

   python run.py

4. Open your browser:

   http://127.0.0.1:5000/

## Supported Resume Formats

- PDF
- DOCX

Maximum upload size: 10 MB.

## Current Project Status

Development in progress.

## Future Enhancements

- Advanced resume analysis.
- Improved skill matching.
- Candidate ranking.
- Screening reports.
- OCR support for image-based resumes.
- Enhanced analytics dashboard.

## Developer

Monashri R

Bachelor of Computer Applications (BCA)
