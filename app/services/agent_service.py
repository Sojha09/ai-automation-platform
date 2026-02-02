def decide_action(urgency: str) -> str:
    if urgency.lower() == "high":
        return "auto_generate"
    return "needs_human_review"
