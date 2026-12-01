from pydantic import BaseModel, Field
from typing import List

class ScannerSchema(BaseModel):
    candidate_name: str = Field(description="Full name of the candidate extracted from the CV")
    candidate_email: str = Field(description="Email address of the candidate extracted from the CV")
    scan_summary: str = Field(description="Summary of candidate's projects, education, experience, and skills (or flaws if rejected)")
    is_accepted: bool = Field(description="True if candidate matches job description requirements, else False")

class GeneratorSchema(BaseModel):
    techincal_questions: List[str] = Field(
        description="List of 6 to 10 deep, specific technical interview questions tailored to the candidate's CV and job description. Must NOT be empty.",min_length=5)

class EvaluatorSchema(BaseModel):
    overall_score: int = Field(
        ge=1, le=10,
        description="Quality score (1-10) of the GENERATED INTERVIEW QUESTIONS ONLY (NOT the candidate). Score >= 7 means the questions are sharp, non-generic, and tailored to the CV & JD."
    )
    eval_summary: str = Field(
        description="Critique of the generated interview questions' quality, depth, and alignment with the CV and Job Description. Do NOT evaluate the candidate."
    )
    strengths: list[str] = Field(
        description="What is good about the generated questions (e.g., probes real projects, tests edge cases, avoids generic textbook questions)."
    )
    weaknesses: list[str] = Field(
        description="Flaws in the generated questions and actionable feedback for the Generator to improve them in the next iteration (e.g., too theoretical, missing coverage of a key JD skill)."
    )