# def extract_skills(text):

#     skills_list = [
#         "python",
#         "fastapi",
#         "django",
#         "flask",
#         "java",
#         "javascript",
#         "sql",
#         "mysql",
#         "postgresql",
#         "docker",
#         "aws",
#         "react"
#     ]

#     extracted_skills = []

#     text = text.lower()

#     for skill in skills_list:

#         if skill in text:
#             extracted_skills.append(skill)

#     return extracted_skills
# def extract_education(text):

#     education_list = [
#         "bca",
#         "bba",
#         "b.tech",
#         "mca",
#         "mba",
#         "m.tech",
#         "b.sc",
#         "m.sc"
#     ]

#     extracted_education = []

#     text = text.lower()

#     for education in education_list:

#         if education in text:
#             extracted_education.append(education)

#     return extracted_education
# def extract_experience(text):

#     text = text.lower()

#     if "fresher" in text:
#         return "Fresher"

#     elif "intern" in text:
#         return "Intern"

#     else:
#         return "Experience details not found"
# import re

# def extract_projects(text):

#     pattern = r"(?ims)^\s*projects\s*$\s*(.*?)(?=^\s*(?:certifications|education|technical skills|skills|experience)\s*$|\Z)"

#     match = re.search(pattern, text)

#     if match:
#         return match.group(1).strip()

#     return "No projects found"

import re


# Skills supported by our Resume Analyzer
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


# Education keywords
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

        if skill.lower() in text:
            extracted_skills.append(skill)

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
