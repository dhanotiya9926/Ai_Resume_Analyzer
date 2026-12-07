
import re


JOB_SKILLS_LIST = [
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


def extract_job_skills(description: str) -> list[str]:

    extracted_skills = []

    text = description.lower()

    for skill in JOB_SKILLS_LIST:

        skill_lower = skill.lower()

        pattern = r"(?<!\w)" + re.escape(skill_lower) + r"(?!\w)"

        if re.search(pattern, text):

            extracted_skills.append(skill_lower)

    return extracted_skills
