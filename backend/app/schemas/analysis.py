from pydantic import BaseModel


class SkillCategory(BaseModel):
    matching: list[str]
    missing: list[str]


class Skills(BaseModel):
    programming_languages: SkillCategory
    frameworks: SkillCategory
    libraries: SkillCategory
    databases: SkillCategory
    cloud: SkillCategory
    developer_tools: SkillCategory
    soft_skills: SkillCategory


class SectionScores(BaseModel):
    technical_skills: int
    experience: int
    projects: int
    education: int
    certifications: int


class KeywordAnalysis(BaseModel):
    critical_missing_keywords: list[str]
    recommended_keywords: list[str]
    overused_keywords: list[str]
    keywords_to_add: list[str]


class AnalysisResponse(BaseModel):
    ats_score: int
    match_percentage: int
    overall_result: str

    section_scores: SectionScores
    skills: Skills
    keyword_analysis: KeywordAnalysis

    strengths: list[str]
    weaknesses: list[str]
    resume_suggestions: list[str]

    interview_probability: str
    hiring_recommendation: str
    executive_summary: str