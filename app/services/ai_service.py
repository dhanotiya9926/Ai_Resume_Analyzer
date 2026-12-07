import json
import time

from google import genai
from google.genai import errors

from app.config import GEMINI_API_KEY


# =========================
# GEMINI CONFIGURATION
# =========================

client = genai.Client(
    api_key=GEMINI_API_KEY
)

MODEL_NAME = "gemini-3.5-flash-lite"


# =========================
# HELPER: PARSE JSON
# =========================

def parse_gemini_json(response_text: str):

    text = response_text.strip()

    if text.startswith("```json"):
        text = text[7:]

    elif text.startswith("```"):
        text = text[3:]

    if text.endswith("```"):
        text = text[:-3]

    return json.loads(text.strip())


# =========================
# DYNAMIC SKILL EXTRACTION
# =========================

def extract_skills_with_ai(text: str, source_type: str = "resume"):

    if not text or len(text.strip()) < 20:
        raise ValueError("Text is too short for skill extraction.")

    prompt = f"""
    You are an expert technical recruiter and skill extraction system.

    Extract technical skills from the following {source_type} text.

    Identify skills dynamically. Do not restrict yourself to a
    predefined skill list.

    Categorize skills into:

    1. programming_languages
    2. frameworks_and_libraries
    3. databases
    4. tools_and_platforms
    5. cloud_and_devops
    6. data_engineering
    7. other_technical_skills

    Rules:
    - Extract only skills supported by the provided text.
    - Do not invent skills.
    - Do not treat job responsibilities as skills.
    - Avoid duplicate skills.
    - Preserve commonly recognized skill names.
    - Return empty arrays when a category has no skills.
    - Return valid JSON only.

    TEXT:
    {text}

    Expected JSON format:

    {{
        "programming_languages": [],
        "frameworks_and_libraries": [],
        "databases": [],
        "tools_and_platforms": [],
        "cloud_and_devops": [],
        "data_engineering": [],
        "other_technical_skills": []
    }}
    """

    try:

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )

        if not response.text:
            raise ValueError("Gemini returned an empty response.")

        result = parse_gemini_json(response.text)

        categories = [
            "programming_languages",
            "frameworks_and_libraries",
            "databases",
            "tools_and_platforms",
            "cloud_and_devops",
            "data_engineering",
            "other_technical_skills"
        ]

        for category in categories:

            if category not in result:
                result[category] = []

            if not isinstance(result[category], list):
                raise ValueError(
                    f"Invalid skill category: {category}"
                )

        return result

    except errors.APIError as e:

        raise RuntimeError(
            f"Gemini skill extraction failed: {e}"
        ) from e

    except json.JSONDecodeError as e:

        raise RuntimeError(
            "Gemini returned invalid JSON during skill extraction."
        ) from e


# =========================
# FLATTEN EXTRACTED SKILLS
# =========================

def get_flat_skills(skill_data: dict):

    all_skills = []

    for skills in skill_data.values():

        if isinstance(skills, list):
            all_skills.extend(skills)

    # Remove duplicates while preserving order
    unique_skills = list(
        dict.fromkeys(
            skill.strip()
            for skill in all_skills
            if isinstance(skill, str) and skill.strip()
        )
    )

    return unique_skills


# =========================
# ATS RESUME ANALYSIS
# =========================

def analyze_resume_with_ai(
    resume_text: str,
    job_description: str
):

    prompt = f"""
    You are an expert ATS resume analyzer.

    Analyze the resume against the job description.

    RESUME:
    {resume_text}

    JOB DESCRIPTION:
    {job_description}

    Return ONLY valid JSON in this format:

    {{
        "ats_score": 75,
        "strengths": ["Python", "FastAPI"],
        "weaknesses": ["Limited cloud experience"],
        "missing_skills": ["Docker", "AWS"],
        "suggestions": [
            "Add more backend projects",
            "Improve resume summary"
        ],
        "overall_feedback": "Good candidate for backend role"
    }}

    Rules:
    - ATS score must be between 0 and 100.
    - Strengths must contain relevant resume evidence.
    - Missing skills must contain job skills absent from resume.
    - Do not invent candidate experience.
    - Suggestions should be practical.
    - Return only JSON.
    """

    max_retries = 3

    for attempt in range(max_retries):

        try:

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt
            )

            if not response.text:
                raise ValueError(
                    "Gemini returned an empty response."
                )

            result = parse_gemini_json(response.text)

            required_keys = [
                "ats_score",
                "strengths",
                "weaknesses",
                "missing_skills",
                "suggestions",
                "overall_feedback"
            ]

            for key in required_keys:

                if key not in result:
                    raise ValueError(
                        f"Gemini response missing key: {key}"
                    )

            score = float(result["ats_score"])

            if not 0 <= score <= 100:
                raise ValueError(
                    "ATS score must be between 0 and 100."
                )

            result["ats_score"] = score

            return result

        except errors.ServerError as e:

            if attempt < max_retries - 1:

                wait_time = 2 ** attempt

                print(
                    f"Gemini server error. "
                    f"Retrying in {wait_time} seconds..."
                )

                time.sleep(wait_time)

            else:

                raise RuntimeError(
                    "Gemini AI service is temporarily unavailable."
                ) from e

        except errors.ClientError as e:

            raise RuntimeError(
                f"Gemini API request failed: {e}"
            ) from e

        except json.JSONDecodeError as e:

            raise RuntimeError(
                "Gemini returned invalid JSON."
            ) from e

    raise RuntimeError(
        "Gemini analysis failed after retries."
    )