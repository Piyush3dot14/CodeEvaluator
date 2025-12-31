from pydantic import BaseModel

class CodeSubmission(BaseModel):
    code: str
    language: str
    problem_id: str

class EvaluationResult(BaseModel):
    score: float
    rubric: str
    breakdown: dict
