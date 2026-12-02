from pydantic import BaseModel, Field

class ResumeAnalysis(BaseModel):
    match_score: int = Field(ge=0, le=100, description="Overall alignment with the job")
    summary: str = Field(description="Brief overall assessment")
    strengths: list[str] = Field(description="Relevant demonstrated strengths")
    matching_skills: list[str] = Field(description="Skills supported by resume and required by JD")
    missing_skills: list[str] = Field(description="Requirements not evidenced in the resume")
    improvements: list[str] = Field(description="Actionable resume improvements")
    interview_topics: list[str] = Field(description="Areas likely worth preparing for")

