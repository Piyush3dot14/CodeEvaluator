from app.evaluator.syntax_check import check_syntax
from app.evaluator.logic_check import logic_score
from app.evaluator.rubric_selector import select_rubric
from app.evaluator.scorer import final_score

def evaluate_code(submission):
    syntax_ok = check_syntax(submission.code)
    logic = logic_score(submission.code)
    rubric = select_rubric(submission.problem_id)

    score = final_score(syntax_ok, logic)

    return {
        "score": score,
        "rubric": rubric,
        "breakdown": {
            "syntax": syntax_ok,
            "logic": logic
        }
    }
