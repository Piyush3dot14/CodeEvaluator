def logic_score(code: str) -> float:
    if "for" in code or "while" in code:
        return 0.7
    return 0.4
