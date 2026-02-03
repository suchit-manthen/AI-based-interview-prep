import uuid

interviews = {}

def create_interview(questions):
    interview_id = str(uuid.uuid4())
    interviews[interview_id] = {
        "questions": questions,
        "current_index": 0,
        "answers": [],
        "scores": [],
        "status": "in_progress"
    }
    return interview_id

def get_interview(interview_id):
    return interviews.get(interview_id)

def save_answer(interview_id, answer_data):
    interviews[interview_id]["answers"].append(answer_data)

def save_score(interview_id, score_data):
    interviews[interview_id]["scores"].append(score_data)

def increment_index(interview_id):
    interviews[interview_id]["current_index"] += 1

def mark_completed(interview_id):
    interviews[interview_id]["status"] = "completed"
