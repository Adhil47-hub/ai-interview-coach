from openai import OpenAI
from dotenv import load_dotenv
from src.models import ResumeAnalysis

load_dotenv()
client = OpenAI()

def analyze_resume(resume_text, job_description):
    system_prompt = """
    You are an expert technical recruiter and resume analyst.

    Analyze the candidate's resume against the provided job description.

    Rules:
    - Only use evidence found in the resume.
    - Never invent skills, qualifications, or experience.
    - Distinguish demonstrated skills from missing requirements.
    - Provide practical and actionable recommendations.
    - Be honest and objective in your assessment.
    """
    response = client.responses.parse(
        model="gpt-5-mini",
        input=[
            {"role": "system", "content": system_prompt},
            {
                "role": "user",
                "content": f"""
                RESUME:
                {resume_text}

                JOB DESCRIPTION:
                {job_description}
                """
            }
        ],
        text_format=ResumeAnalysis
    )
    return response.output_parsed
    