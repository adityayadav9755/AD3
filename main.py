from database import ChatDatabase
import requests

API_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:1.5b"

db = ChatDatabase()
db.create_tables()
messages = []

print(db.get_conversations())
cid = int(input("Enter conversation id to choose or 0 for new conversation: "))
if cid == 0:
    title = input("Enter title of the conversation: ")
    cid = db.create_conversation(title=title)
else:
    history = db.get_history(cid)
    for message in history:
        messages.append({
            "role": message[0],
            "content": message[1]
        })
        if message[0] == "user":
            print(">> " + message[1])
        else:
            print("-> " + message[1]) 

while True:
    input_str = input(">> ")

    if input_str == "exit":
        break

    messages.append({
        "role": "user",
        "content": input_str
    })
    db.insert_message(cid=cid, role="user", content=input_str)

    request = {
                "model" : MODEL,
                "messages" : messages,
                "stream" : False
            }

    try:
        response = requests.post(API_URL, json = request, timeout=120)
        response.raise_for_status()
    except requests.exceptions.RequestException:
        print("An error occurred. We're apologize for the inconvinience.")
        break
    answer = response.json()["message"]["content"]
    print("-> " + answer)
    messages.append({
        "role" : "assistant",
        "content" : answer
    })
    db.insert_message(cid=cid, role="assistant", content=answer)

db.close()
