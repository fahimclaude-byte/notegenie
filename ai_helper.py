"""
ai_helper.py  --  NoteGenie AI layer
====================================
All AI / LLM operations. This is the "AI" half of the project.

We send the note text to a Large Language Model (LLM) and get back:
  - a short summary
  - the key concepts
  - tags
  - an auto-generated title
  - a multiple-choice quiz
  - answers to questions about the note

It uses the OpenAI Python SDK, which works with many providers by simply
changing API_KEY, BASE_URL, and MODEL in config.py.
"""

import json
from openai import OpenAI
from config import API_KEY, BASE_URL, MODEL

# One reusable client for the whole app.
client = OpenAI(api_key=API_KEY, base_url=BASE_URL)


def _ask_ai(system_prompt, user_prompt, temperature=0.4):
    """Send a request to the LLM and return the text reply.

    Wrapped in try/except so a wrong key or no internet shows a friendly
    message on the page instead of crashing the whole app.
    """
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=temperature,
        )
        return response.choices[0].message.content.strip()
    except Exception as error:
        return f"[AI error: {error}]"


def generate_title(content):
    """Create a short, clear title (max ~8 words)."""
    system = "You write short, clear titles for study notes. Reply with ONLY the title, no quotes."
    user = f"Write a concise title (max 8 words) for these study notes:\n\n{content}"
    return _ask_ai(system, user, temperature=0.5)


def generate_summary(content):
    """Summarize the note in 2-3 sentences."""
    system = "You are a helpful study assistant. Summarize clearly and simply."
    user = f"Summarize these study notes in 2-3 sentences:\n\n{content}"
    return _ask_ai(system, user)


def extract_key_concepts(content):
    """Pull out 4-6 key concepts, one per line."""
    system = "You extract the most important key concepts from study material."
    user = (
        "List the 4-6 most important key concepts from the notes below. "
        "Return each concept on its own line, starting with '- '. "
        "Keep each one short.\n\n" + content
    )
    return _ask_ai(system, user, temperature=0.3)


def generate_tags(content):
    """Generate 3-5 topic tags, comma separated."""
    system = "You generate short topic tags for organizing notes."
    user = (
        "Give 3 to 5 short topic tags for these notes. "
        "Reply with ONLY the tags, comma separated, no other text.\n\n" + content
    )
    return _ask_ai(system, user, temperature=0.3)


def generate_quiz(content, num_questions=3):
    """Generate multiple-choice questions as a Python list.

    We ask the model to reply in strict JSON so Python can read it reliably.
    Each item: {question, options (list of 4), answer (a letter)}.
    """
    system = (
        "You are a teacher who writes quiz questions. "
        "You always reply with valid JSON and nothing else."
    )
    user = f"""Create {num_questions} multiple-choice questions to test understanding of the notes below.

Reply with ONLY a JSON array in exactly this format (no markdown, no extra text):
[
  {{
    "question": "the question text",
    "options": ["A. ...", "B. ...", "C. ...", "D. ..."],
    "answer": "A"
  }}
]

Notes:
{content}
"""
    raw = _ask_ai(system, user, temperature=0.5)

    # Models sometimes wrap JSON in ```json ... ``` fences. Remove them.
    cleaned = raw.replace("```json", "").replace("```", "").strip()
    try:
        return json.loads(cleaned)
    except Exception:
        return []  # return empty list so the page still loads


def answer_question(content, question):
    """Answer a user's question using ONLY this note's content."""
    system = (
        "You answer questions using ONLY the provided study notes. "
        "If the answer is not in the notes, say you cannot find it in the notes."
    )
    user = f"Notes:\n{content}\n\nQuestion: {question}\n\nAnswer:"
    return _ask_ai(system, user)
