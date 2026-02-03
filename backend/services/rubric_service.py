def calculate_score(scores):
    clarity = scores["clarity"]
    correctness = scores["correctness"]
    depth = scores["depth"]

    final_score = (
        clarity * 0.3 +
        correctness * 0.4 +
        depth * 0.3
    )

    return round(final_score, 2)
