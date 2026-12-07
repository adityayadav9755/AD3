import requests

API_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:1.5b"
messages = []

while True:
    input_str = input(">> ")

    if input_str == "exit":
        break

    messages.append({
        "role" : "user",
        "content" : input_str
    })

    request = {
                "model" : MODEL,
                "messages" : messages,
                "stream" : False
            }

    response = requests.post(API_URL, json = request).json()["message"]["content"]
    print(response)
    messages.append({
        "role" : "assistant",
        "content" : response
    })
