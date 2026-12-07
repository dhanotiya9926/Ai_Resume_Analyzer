
import re


SKILLS_LIST = [
    "Python",
    "Java",
    "C",
    "C++",
    "JavaScript",
    "TypeScript",
    "FastAPI",
    "Django",
    "Flask",
    "React",
    "HTML",
    "CSS",
    "SQL",
    "MySQL",
    "PostgreSQL",
    "MongoDB",
    "SQLAlchemy",
    "Docker",
    "AWS",
    "Git",
    "GitHub",
    "Machine Learning",
    "Deep Learning",
    "Data Analysis",
    "Pandas",
    "NumPy",
    "REST API",
    "Redis",
    "Linux",
    "OOP",
    "Data Structures",
    "Algorithms"
]


EDUCATION_LIST = [
    "BCA",
    "B.Tech",
    "MCA",
    "M.Tech",
    "B.Sc",
    "M.Sc",
    "MBA",
    "Bachelor",
    "Master",
    "Graduation",
    "Diploma",
    "PhD"
]


# Extract skills from resume
def extract_skills(resume_text: str) -> list[str]:

    extracted_skills = []

    text = resume_text.lower()

    for skill in SKILLS_LIST:

        skill_lower = skill.lower()

        # Special handling for short skills like C
        pattern = r"(?<!\w)" + re.escape(skill_lower) + r"(?!\w)"

        if re.search(pattern, text):

            extracted_skills.append(skill_lower)

    return extracted_skills


# Extract education details
def extract_education(resume_text: str) -> list[str]:

    extracted_education = []

    text = resume_text.lower()

    for education in EDUCATION_LIST:

        if education.lower() in text:

            extracted_education.append(education)

    return extracted_education


# Extract experience information
def extract_experience(resume_text: str) -> str:

    text = resume_text.lower()

    if "fresher" in text:
        return "Fresher"

    if "internship" in text or "intern" in text:
        return "Internship Experience"

    if "experience" in text or "professional" in text:
        return "Experienced"

    return "Not Specified"


# Extract project section
def extract_projects(resume_text: str) -> list[str]:

    pattern = (
        r"projects?\s*[:\-]?\s*(.*?)"
        r"(?=\n\s*(education|experience|skills|"
        r"certifications|achievements)\b|$)"
    )

    match = re.search(
        pattern,
        resume_text,
        re.IGNORECASE | re.DOTALL
    )

    if match:

        project_text = match.group(1).strip()

        if project_text:
            return [project_text]

    return []


# Analyze complete resume
def analyze_resume(resume_text: str) -> dict:

    skills = extract_skills(resume_text)

    education = extract_education(resume_text)

    experience = extract_experience(resume_text)

    projects = extract_projects(resume_text)

    return {
        "skills": skills,
        "education": education,
        "experience": experience,
        "projects": projects
    }
