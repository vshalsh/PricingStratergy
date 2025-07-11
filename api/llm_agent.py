import requests

def ask_llm(question: str, ollama_url="http://localhost:11434/api/generate", model="mistral"):
    payload = {
        "model": model,
        "prompt": question,
        "stream": False
    }
    try:
        resp = requests.post(ollama_url, json=payload, timeout=15)
        resp.raise_for_status()
        data = resp.json()
        return data.get("response", "No answer from LLM.")
    except Exception as e:
        return f"LLM error: {e}"
