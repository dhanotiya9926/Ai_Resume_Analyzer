from app.services.ai_service import (
    extract_skills_with_ai,
    get_flat_skills
)

from app.services.job_service import extract_job_skills


# Match Resume Skills with Job Required Skills
def match_skills(
    resume_skills: list[str],
    job_skills: list[str]
) -> dict:

    # Normalize resume skills
    normalized_resume_skills = {
        skill.strip().lower()
        for skill in resume_skills
        if skill and skill.strip()
    }

    # Normalize job skills and remove duplicates
    normalized_job_skills = list(dict.fromkeys(
        skill.strip().lower()
        for skill in job_skills
        if skill and skill.strip()
    ))

    matched_skills = []
    missing_skills = []

    for skill in normalized_job_skills:

        if skill in normalized_resume_skills:
            matched_skills.append(skill)

        else:
            missing_skills.append(skill)

    total_skills = len(normalized_job_skills)

    if total_skills == 0:
        match_percentage = 0

    else:
        match_percentage = (
            len(matched_skills) / total_skills
        ) * 100

    return {
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_percentage": round(match_percentage, 2)
    }


# Match Resume Text with Job Description
def match_resume_with_job(
    resume_text: str,
    job_description: str
) -> dict:

    # Extract resume skills using Gemini AI
    resume_skill_data = extract_skills_with_ai(
        resume_text,
        source_type="resume"
    )

    resume_skills = get_flat_skills(resume_skill_data)

    # Extract job skills
    job_skills = extract_job_skills(job_description)

    # Compare resume skills with job skills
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