
import re
from app.matcher import detect_skills


def analyze_resume(resume_text):

    if not isinstance(resume_text, str) or not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")

    text = resume_text.strip()

    # Extract email address
    email_match = re.search(
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
        text
    )

    # Extract phone number
    phone_match = re.search(
        r"(?<!\d)(?:\+?\d{1,3}[-.\s]?)?(?:\d[-.\s]?){9,12}(?!\d)",
        text
    )

    # Detect recognised skills
    skills = detect_skills(text)

    # Extract possible education-related sentences
    sentences = re.split(r'(?<=[.!?])\s+', text)

    education = [
        sentence.strip()
        for sentence in sentences
        if re.search(
            r"\b(BCA|B\.?Sc|B\.?Com|B\.?A|MCA|M\.?Sc|degree|bachelor|"
            r"master|university|college|diploma)\b",
            sentence,
            re.IGNORECASE
        )
    ]

    # Extract experience-related sentences
    experience = [
        sentence.strip()
        for sentence in sentences
        if re.search(
            r"\b(internship|intern|experience|worked|employment|"
            r"professional|years of experience)\b",
            sentence,
            re.IGNORECASE
        )
    ]

    # Extract project-related sentences
    projects = [
        sentence.strip()
        for sentence in sentences
        if re.search(
            r"\b(project|developed|designed|implemented|built)\b",
            sentence,
            re.IGNORECASE
        )
    ]

    return {
        "email": email_match.group(0) if email_match else None,
        "phone": phone_match.group(0) if phone_match else None,
        "skills": skills,
        "education": education,
        "experience": experience,
        "projects": projects
    }
