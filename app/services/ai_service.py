
import json
import time

from google import genai
from google.genai import errors

from app.config import GEMINI_API_KEY


client = genai.Client(
    api_key=GEMINI_API_KEY
)

MODEL_NAME = "gemini-3.5-flash-lite"


def analyze_resume_with_ai(resume_text: str, job_description: str):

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
    - Strengths must contain relevant resume skills.
    - Missing skills must contain job skills absent from resume.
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
                raise ValueError("Gemini returned an empty response")

            result_text = response.text.strip()

            # Remove Markdown JSON fences if present
            if result_text.startswith("```json"):
                result_text = result_text[7:]

            elif result_text.startswith("```"):
                result_text = result_text[3:]

            if result_text.endswith("```"):
                result_text = result_text[:-3]

            result_text = result_text.strip()

            result = json.loads(result_text)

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
                raise ValueError("ATS score must be between 0 and 100")

            result["ats_score"] = score

            return result

        except errors.ServerError as e:

            # Retry temporary server errors such as 503
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt
                print(
                    f"Gemini server error. "
                    f"Retrying in {wait_time} seconds..."
                )
                time.sleep(wait_time)

            else:
                raise RuntimeError(
                    "Gemini AI service is temporarily unavailable. "
                    "Please try again later."
                ) from e

        except errors.ClientError as e:

            # Client errors such as invalid API key or bad request
            raise RuntimeError(
                f"Gemini API request failed: {e}"
            ) from e

        except json.JSONDecodeError as e:

            raise RuntimeError(
                "Gemini returned invalid JSON response."
            ) from e

    raise RuntimeError("Gemini analysis failed after retries")
