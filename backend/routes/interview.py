from flask import Blueprint, request, jsonify

from services.question_service import generate_questions
from services.gemini_service import generate_text
from services.rubric_service import calculate_score
from services.scorecard_service import generate_scorecard

from models.interview_store import (
    create_interview,
    get_interview,
    save_answer,
    save_score,
    increment_index,
    mark_completed
)

from utils.prompt_templates import EVALUATION_PROMPT
from utils.json_parser import extract_json

interview_bp = Blueprint("interview", __name__)

# -------------------- START INTERVIEW --------------------
@interview_bp.route("/start", methods=["POST"])
def start_interview():
    role = request.json.get("role", "Software Engineer")

    questions = generate_questions(role, count=5)
    interview_id = create_interview(questions)

    return jsonify({
        "interview_id": interview_id,
        "question": questions[0],
        "question_number": 1,
        "total_questions": len(questions)
    })


# -------------------- SUBMIT ANSWER --------------------
@interview_bp.route("/submit", methods=["POST"])
def submit_answer():
    data = request.json
    interview_id = data.get("interview_id")
    answer = data.get("answer")

    interview = get_interview(interview_id)
    if not interview or interview["status"] == "completed":
        return jsonify({"error": "Invalid or completed interview"}), 400

    index = interview["current_index"]
    question = interview["questions"][index]

    prompt = EVALUATION_PROMPT.format(
        question=question,
        answer=answer
    )

    try:
        ai_response = generate_text(prompt)
        scores = extract_json(ai_response)

        if not scores:
            raise ValueError("Invalid AI JSON")

        evaluation_mode = "ai"

    except Exception:
        scores = {
            "clarity": 2,
            "correctness": 2,
            "depth": 2,
            "feedback": "Fallback score assigned."
        }
        evaluation_mode = "fallback"

    final_score = calculate_score(scores)

    save_answer(interview_id, answer)
    save_score(interview_id, {
        "question": question,
        "scores": scores,
        "final_score": final_score,
        "evaluation_mode": evaluation_mode
    })

    increment_index(interview_id)

    # -------------------- CHECK COMPLETION --------------------
    if interview["current_index"] >= len(interview["questions"]):
        mark_completed(interview_id)
        return jsonify({
            "status": "completed",
            "scorecard": generate_scorecard(interview)
        })

    # -------------------- NEXT QUESTION --------------------
    return jsonify({
        "question": interview["questions"][interview["current_index"]],
        "question_number": interview["current_index"] + 1,
        "total_questions": len(interview["questions"])
    })
