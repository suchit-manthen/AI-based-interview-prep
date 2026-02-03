def generate_scorecard(interview):
    scores = interview["scores"]

    total = sum(s["final_score"] for s in scores)
    avg_score = round(total / len(scores), 2)

    return {
        "total_questions": len(scores),
        "average_score": avg_score,
        "details": scores,
        "verdict": verdict(avg_score)
    }

def verdict(score):
    if score >= 4:
        return "Strong"
    elif score >= 3:
        return "Average"
    return "Needs Improvement"
