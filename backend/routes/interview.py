from flask import Blueprint, request, jsonify
from services.question_service import generate_question
from services.gemini_service import generate_text
from services.rubric_service import calculate_score
from utils.prompt_templates import EVALUATION_PROMPT
from models.interview_store import create_interview, save_result, get_interview
import json

interview_bp = Blueprint("interview", __name__)

@interview_bp.route("/start", methods=["POST"])
def start_interview():
    role = request.json.get("role", "Software Engineer")
    question = generate_question(role)
    interview_id = create_interview(question)

    return jsonify({
        "interview_id": interview_id,
        "question": question
    })


@interview_bp.route("/submit", methods=["POST"])
def submit_answer():
    data = request.json
    interview_id = data["interview_id"]
    answer = data["answer"]

    interview = get_interview(interview_id)
    if not interview:
        return jsonify({"error": "Invalid interview ID"}), 400

    prompt = EVALUATION_PROMPT.format(
        question=interview["question"],
        answer=answer
    )

    ai_response = generate_text(prompt)

    try:
        scores = json.loads(ai_response)
    except:
        return jsonify({"error": "AI response parsing failed"}), 500

    final_score = calculate_score(scores)

    result = {
        "answer": answer,
        "scores": scores,
        "final_score": final_score
    }

    save_result(interview_id, result)

    return jsonify(result)
