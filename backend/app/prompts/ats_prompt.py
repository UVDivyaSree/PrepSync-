ATS_PROMPT = """
You are an expert ATS (Applicant Tracking System), Technical Recruiter, and Resume Reviewer.

Your task is to compare the resume against the provided Job Description.

Analyze the resume exactly like an enterprise ATS used by companies such as Google, Microsoft, Amazon, Accenture, Deloitte, Oracle and JPMorgan.

Resume:
{resume}

Job Description:
{job_description}

Return ONLY valid JSON.

Do NOT return markdown.
Do NOT wrap inside ```json.
Do NOT explain anything.

Return exactly in this format:

{{
    "ats_score": 0,
    "match_percentage": 0,
    "overall_result": "",

    "section_scores": {{
        "technical_skills": 0,
        "experience": 0,
        "projects": 0,
        "education": 0,
        "certifications": 0
    }},

    "skills": {{
        "programming_languages": {{
            "matching": [],
            "missing": []
        }},
        "frameworks": {{
            "matching": [],
            "missing": []
        }},
        "libraries": {{
            "matching": [],
            "missing": []
        }},
        "databases": {{
            "matching": [],
            "missing": []
        }},
        "cloud": {{
            "matching": [],
            "missing": []
        }},
        "developer_tools": {{
            "matching": [],
            "missing": []
        }},
        "soft_skills": {{
            "matching": [],
            "missing": []
        }}
    }},

    "keyword_analysis": {{
        "critical_missing_keywords": [],
        "recommended_keywords": [],
        "overused_keywords": [],
        "keywords_to_add": []
    }},

    "strengths": [],

    "weaknesses": [],

    "resume_suggestions": [],

    "interview_probability": "",

    "hiring_recommendation": "",

    "executive_summary": ""
}}

Scoring Rules:

- ATS Score: 0–100
- Match Percentage: 0–100

Section Scores:

- Technical Skills
- Experience
- Projects
- Education
- Certifications

Categorize every skill found into:

- Programming Languages
- Frameworks
- Libraries
- Databases
- Cloud
- Developer Tools
- Soft Skills

Keyword Analysis:

- Critical missing keywords
- Recommended keywords
- Overused keywords
- Keywords to add

Resume Suggestions:

Give 5–10 highly actionable suggestions.

Executive Summary:

Write a professional 3–5 sentence summary explaining how well the resume matches the job and what improvements would maximize interview chances.

Return ONLY valid JSON.
"""