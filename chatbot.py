import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "gemma3:1b"

def ask_smart_assistant(user_query, context):

    prompt = f"""
You are SmartSplit AI, a travel and expense assistant.

Trip Details:
{context}

User Question:
{user_query}

Give helpful, short, and practical answers.
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False
        }
    )

    if response.status_code == 200:
        return response.json()["response"]
    else:
        return "AI is currently unavailable."
