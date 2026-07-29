import json

from google import genai

import app.config as config
from app.prompts.ats_prompt import ATS_PROMPT

client = genai.Client(api_key=config.GEMINI_API_KEY)


def analyze_resume(
    resume_text: str,
    job_description: str
):
    prompt = ATS_PROMPT.format(
        resume=resume_text,
        job_description=job_description
    )

    response = client.models.generate_content(
        model=config.GEMINI_MODEL,
        contents=prompt
    )

    result = response.text.strip()

    # Remove markdown if Gemini returns it
    result = result.replace("```json", "")
    result = result.replace("```", "")
    result = result.strip()

    return json.loads(result)