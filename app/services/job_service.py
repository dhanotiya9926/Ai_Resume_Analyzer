from app.services.ai_service import (
    extract_skills_with_ai,
    get_flat_skills
)


def extract_job_skills(description: str) -> list[str]:

    if not description or not description.strip():
        return []

    # Extract skills dynamically using Gemini AI
    skill_data = extract_skills_with_ai(
        description,
        source_type="job_description"
    )

    # Convert categorized skills into a flat list
    extracted_skills = get_flat_skills(skill_data)

    return [
        skill.lower()
        for skill in extracted_skills
    ]