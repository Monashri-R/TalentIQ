
import re


# ==========================================
# TALENTIQ - SKILL RECOGNITION DATABASE
# ==========================================

SKILLS = [
    # Programming Languages
    "python", "java", "javascript", "typescript",
    "c", "c++", "c#", "php", "ruby", "go", "golang",
    "kotlin", "swift", "r", "dart", "scala",

    # Web Technologies
    "html", "html5", "css", "css3",
    "bootstrap", "tailwind css", "sass",
    "react", "react.js", "angular", "vue.js",
    "node.js", "express.js", "next.js",
    "jquery", "wordpress", "web development",

    # Backend Frameworks
    "flask", "django", "fastapi", "spring boot",
    "laravel", "asp.net", "ruby on rails",

    # Databases
    "sql", "mysql", "postgresql", "sqlite",
    "mongodb", "oracle", "microsoft sql server",
    "redis", "firebase", "database management",

    # Data Analytics
    "excel", "advanced excel", "power bi",
    "tableau", "data analysis", "data visualization",
    "pandas", "numpy", "matplotlib", "statistics",
    "data cleaning", "data science",

    # Artificial Intelligence
    "artificial intelligence", "machine learning",
    "deep learning", "natural language processing",
    "nlp", "computer vision", "generative ai",
    "prompt engineering", "tensorflow", "pytorch",
    "scikit-learn", "openai", "gemini",

    # Cloud Computing
    "aws", "microsoft azure", "google cloud",
    "cloud computing", "cloud architecture",
    "amazon ec2", "amazon s3",

    # DevOps and Tools
    "git", "github", "gitlab", "docker",
    "kubernetes", "jenkins", "ci/cd",
    "linux", "bash", "postman", "vs code",

    # APIs and Software Concepts
    "rest api", "restful api", "graphql",
    "api integration", "crud operations",
    "object oriented programming", "oop",
    "data structures", "algorithms",
    "debugging", "software testing",
    "unit testing", "automation testing",
    "agile", "scrum", "software development",

    # Office and Management
    "ms word", "ms powerpoint", "ms access",
    "microsoft office", "data entry",
    "project management", "business analysis",
    "erp", "crm",

    # Professional Skills
    "communication", "leadership", "teamwork",
    "problem solving", "time management",
    "critical thinking", "adaptability",
    "creativity", "interpersonal skills",
    "customer service", "collaboration",
]


# ==========================================
# SKILL ALIASES
# ==========================================

ALIASES = {
    "html5": "html",
    "css3": "css",
    "react.js": "react",
    "golang": "go",
    "nlp": "natural language processing",
    "restful api": "rest api",
    "oop": "object oriented programming",
    "advanced excel": "excel",
}


# ==========================================
# TEXT NORMALIZATION
# ==========================================

def normalize_text(text):
    text = str(text or "").lower()
    text = text.replace("&", " and ")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


# ==========================================
# SKILL DETECTION
# ==========================================

def detect_skills(text):

    text = normalize_text(text)
    found_skills = set()

    # Check longer skills first
    sorted_skills = sorted(
        SKILLS,
        key=len,
        reverse=True
    )

    for skill in sorted_skills:

        pattern = (
    r"(?<![a-z0-9+#])"
    + re.escape(skill)
    + r"(?![a-z0-9+#])"
)
        
        if re.search(pattern, text):

            canonical_skill = ALIASES.get(
                skill,
                skill
            )

            found_skills.add(canonical_skill)

    return sorted(found_skills)


# ==========================================
# RESUME MATCH CALCULATION
# ==========================================

def calculate_match(resume_text, job_description):

    resume_skills = set(
        detect_skills(resume_text)
    )

    required_skills = set(
        detect_skills(job_description)
    )

    matching_skills = sorted(
        resume_skills & required_skills
    )

    missing_skills = sorted(
        required_skills - resume_skills
    )

    if required_skills:

        score = round(
            len(matching_skills)
            / len(required_skills)
            * 100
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
