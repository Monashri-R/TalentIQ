
import re


# Skills our matching engine can recognise
SKILLS = [
    "python",
    "java",
    "javascript",
    "html",
    "css",
    "c++",
    "sql",
    "mysql",
    "mongodb",
    "flask",
    "django",
    "excel",
    "power bi",
    "tableau",
    "machine learning",
    "data analysis",
    "communication",
    "leadership",
    "teamwork",
    "problem solving",
    "project management",
    "git",
    "github",
    "react",
    "node.js",
    "aws",
    "cloud computing",
]


def detect_skills(text):
    text = text.lower()
    found_skills = []

    for skill in SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    return found_skills


def calculate_match(resume_text, job_description):

    resume_skills = set(detect_skills(resume_text))
    required_skills = set(detect_skills(job_description))

    matching_skills = sorted(resume_skills & required_skills)

    missing_skills = sorted(required_skills - resume_skills)

    if required_skills:
        score = round(
            len(matching_skills) / len(required_skills) * 100
        )
    else:
        score = 0

    return {
        "score": score,
        "matching_skills": matching_skills,
        "missing_skills": missing_skills,
        "resume_skills": sorted(resume_skills),
        "required_skills": sorted(required_skills),
    }
