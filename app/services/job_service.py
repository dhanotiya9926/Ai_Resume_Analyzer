def extract_job_skills(description):

    skills_list = [
        "python",
        "fastapi",
        "django",
        "flask",
        "java",
        "javascript",
        "sql",
        "mysql",
        "postgresql",
        "sqlalchemy",
        "docker",
        "aws",
        "react"
    ]

    extracted_skills = []

    description = description.lower()

    for skill in skills_list:
        if skill in description:
            extracted_skills.append(skill)

    return extracted_skills