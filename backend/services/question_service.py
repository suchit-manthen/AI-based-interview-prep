from utils.prompt_templates import QUESTION_PROMPT
from services.gemini_service import generate_text

def generate_question(role):
    prompt = QUESTION_PROMPT.format(role=role)
    return generate_text(prompt).strip()
