from pydantic import BaseModel, Field

class ResumeAnalysis(BaseModel):
    match_score: int = Field(ge=0, le=100, description="Overall alignment with the job")
    summary: str = Field(description="Brief overall assessment")
    strengths: list[str] = Field(description="Relevant demonstrated strengths")
    matching_skills: list[str] = Field(description="Skills supported by resume and required by JD")
    missing_skills: list[str] = Field(description="Requirements not evidenced in the resume")
    improvements: list[str] = Field(description="Actionable resume improvements")
    interview_topics: list[str] = Field(description="Areas likely worth preparing for")

class InterviewQuestion(BaseModel):
    question: str = Field(description="Actual Interview questions based on the resume and job description")
    topic: str = Field(description="Topic for interview preparation based on the resume and job description")
    difficulty: str = Field(description="Easy, Medium, Hard")
    evaluation_criteria: list[str] = Field(description="What a good answer should cover")

class InterviewQuestionSet(BaseModel):
    question_set: list[InterviewQuestion] = Field(
        min_length=10,
        max_length=10,
    )
    
class AnswerEvaluation(BaseModel):
    score: int = Field(ge=0, le=100, description="Score out of 100")
    strengths: list[str] = Field(description="What was good")
    weaknesses: list[str] = Field(description="What was missing or could be improved")
    feedback: str = Field(description="Internal Evaluation")
    needs_follow_up: bool = Field(description="Whether a follow-up question is needed")
    follow_up_question: str | None = None 

class FollowUpExchange(BaseModel):
    question: str
    answer: str
    evaluation: AnswerEvaluation

class InterviewResponse(BaseModel):
    question: InterviewQuestion
    answer: str
    evaluation: AnswerEvaluation
    follow_ups: list[FollowUpExchange] = Field(
        default_factory=list, 
        max_length=2
        )