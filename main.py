from database import ChatDatabase
from chatbot import ChatBot
import requests

if __name__ == "__main__":

    db = ChatDatabase()
    db.create_tables()

    print(db.get_conversations())
    conversation_id = int(input("Enter conversation id to choose or 0 for new conversation: "))
    if conversation_id == 0:
        title = input("Enter title of the conversation: ")
        conversation_id = db.create_conversation(title=title)

    bot = ChatBot(db=db, convo_id=conversation_id)

    for message in bot.messages:
        if message["role"] == "user":
            print(">> " + message["content"])
        else:
            print("-> " + message["content"])

    try:
        while True:
            input_str = input(">> ")

            if input_str == "exit":
                break

            try:
                print("-> " + bot.send_message(input_str))
            except requests.exceptions.RequestException as e:
                print(f"Connection error: {e}")
                break
            except (KeyError, TypeError) as e:
                print(f"Unexpected API response: {e}")
                break

    finally:
        db.close()
