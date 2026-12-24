
import re
from app.matcher import detect_skills


def analyze_job_description(job_description):

    if not isinstance(job_description, str) or not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    text = job_description.strip()

    # Identify recognised skills
    required_skills = detect_skills(text)

    # Extract sentences as job responsibilities and requirements
    sentences = re.split(r'(?<=[.!?])\s+', text)

    responsibilities = [
        sentence.strip()
        for sentence in sentences
        if re.search(
            r"\b(responsible|responsibilities|manage|develop|design|create|"
            r"maintain|support|analyse|analyze|coordinate|perform|handle)\b",
            sentence,
            re.IGNORECASE
        )
    ]

    qualifications = [
        sentence.strip()
        for sentence in sentences
        if re.search(
            r"\b(degree|bachelor|master|qualification|experience|diploma|"
            r"graduate|certification)\b",
            sentence,
            re.IGNORECASE
        )
    ]

    return {
        "required_skills": required_skills,
        "responsibilities": responsibilities,
        "qualifications": qualifications,
        "total_required_skills": len(required_skills)
    }
