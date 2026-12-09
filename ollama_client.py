import requests

API_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:1.5b"

def get_response(messages):
    request = {
                "model" : MODEL,
                "messages" : messages,
                "stream" : False
            }

    response = requests.post(API_URL, json=request, timeout=120)
    response.raise_for_status()
    return response.json()
    