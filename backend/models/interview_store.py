import uuid

interviews = {}

def create_interview(question):
    interview_id = str(uuid.uuid4())
    interviews[interview_id] = {
        "question": question,
        "answer": None,
        "score": None
    }
    return interview_id

def save_result(interview_id, result):
    interviews[interview_id].update(result)

def get_interview(interview_id):
    return interviews.get(interview_id)
