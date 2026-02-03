QUESTION_PROMPT = """
You are an interviewer.

Role: {role}
Difficulty: Easy

Ask ONE simple interview question.
Return only the question text.
"""

EVALUATION_PROMPT = """
You are evaluating an interview answer.

Question:
{question}

Answer:
{answer}

Evaluate on:
- clarity (0-5)
- correctness (0-5)
- depth (0-5)

Return JSON only:
{{
  "clarity": number,
  "correctness": number,
  "depth": number,
  "feedback": "short feedback"
}}
"""
MULTI_QUESTION_PROMPT = """
You are an interviewer for the role of {role}.

Generate {count} DIFFERENT interview questions.
Rules:
- No repeated questions
- Short and clear
- Text only

Return as a JSON array of strings.
"""
