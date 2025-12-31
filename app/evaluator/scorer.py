def final_score(syntax_ok: bool, logic: float) -> float:
    if not syntax_ok:
        return 0.0
    return round(logic * 100, 2)
