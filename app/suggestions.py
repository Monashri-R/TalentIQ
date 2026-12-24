def generate_suggestions(missing_skills):
    suggestions = []

    for skill in missing_skills:
        suggestions.append(
            f"Consider learning or gaining practical experience in {skill}."
        )

    if not missing_skills:
        suggestions.append(
            "Your resume covers all detected skills in this job description. "
            "Review your project experience and achievements too."
        )

    return suggestions