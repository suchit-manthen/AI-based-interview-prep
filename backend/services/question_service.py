from services.gemini_service import generate_text
from utils.prompt_templates import MULTI_QUESTION_PROMPT
from utils.json_parser import extract_json

question_set_cache = {}

def generate_questions(role, count=5):
    cache_key = f"{role}_{count}"

    if cache_key in question_set_cache:
        return question_set_cache[cache_key]

    prompt = MULTI_QUESTION_PROMPT.format(
        role=role,
        count=count
    )

    ai_response = generate_text(prompt)
    questions = extract_json(ai_response)

    # Safety fallback
    if not questions or not isinstance(questions, list):
        questions = [
            "Explain REST vs GraphQL.",
            "What is the purpose of the alt attribute in HTML?",
            "What is HTTP and how does it work?",
            "Explain the difference between GET and POST.",
            "What is semantic HTML?"
        ]

    question_set_cache[cache_key] = questions
    return questions
