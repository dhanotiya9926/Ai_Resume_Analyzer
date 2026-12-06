# def match_skills(resume_skills, job_skills):

#     matched_skills = []

#     for skill in job_skills:
#         if skill in resume_skills:
#             matched_skills.append(skill)

#     missing_skills = []

#     for skill in job_skills:
#         if skill not in resume_skills:
#             missing_skills.append(skill)

#     total_skills = len(job_skills)

#     if total_skills == 0:
#         match_percentage = 0
#     else:
#         match_percentage = (
#             len(matched_skills) / total_skills
#         ) * 100

#     return {
#         "matched_skills": matched_skills,
#         "missing_skills": missing_skills,
#         "match_percentage": round(match_percentage, 2)
#     }


from app.services.resume_service import extract_skills
from app.services.job_service import extract_job_skills


# Match Resume Skills with Job Required Skills
def match_skills(
    resume_skills: list[str],
    job_skills: list[str]
) -> dict:

    matched_skills = []

    for skill in job_skills:
        if skill in resume_skills:
            matched_skills.append(skill)

    missing_skills = []

    for skill in job_skills:
        if skill not in resume_skills:
            missing_skills.append(skill)

    total_skills = len(job_skills)

    if total_skills == 0:
        match_percentage = 0

    else:
        match_percentage = (
            len(matched_skills) / total_skills
        ) * 100

    return {
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_percentage": round(
            match_percentage, 2
        )
    }


# Match Resume Text with Job Description
def match_resume_with_job(
    resume_text: str,
    job_description: str
) -> dict:

    # Extract skills from resume
    resume_skills = extract_skills(resume_text)

    # Extract required skills from job description
    job_skills = extract_job_skills(job_description)

    # Match extracted skills
    result = match_skills(
        resume_skills,
        job_skills
    )

    return {
        "resume_skills": resume_skills,
        "job_skills": job_skills,
        "matched_skills": result["matched_skills"],
        "missing_skills": result["missing_skills"],
        "matching_percentage": result["match_percentage"]
    }
