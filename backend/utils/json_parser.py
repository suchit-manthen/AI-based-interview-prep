import json
import re

def extract_json(text: str):
    """
    Extracts the first JSON object found in a string.
    Returns dict or None.
    """
    try:
        match = re.search(r"\{[\s\S]*\}", text)
        if not match:
            return None
        return json.loads(match.group())
    except json.JSONDecodeError:
        return None
