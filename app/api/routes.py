from fastapi import APIRouter
from app.api.schemas import CodeSubmission
from app.evaluator.pipeline import evaluate_code

router = APIRouter(prefix="/evaluate", tags=["Evaluation"])

@router.post("/")
def evaluate(submission: CodeSubmission):
    return evaluate_code(submission)
