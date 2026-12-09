from ollama_client import get_response

class ChatBot:
    def __init__(self, db, convo_id):
        self.db = db
        self.cid = convo_id
        self.messages = []

        system_prompt = self.db.get_system_prompt()
        if system_prompt is not None:
            self.messages.insert(0, {
                "role": "system",
                "content": system_prompt
            })
        history = self.db.get_history(self.cid)
        for message in history:
            self.messages.append({
                "role": message[0],
                "content": message[1]
            })           

    def send_message(self, input_str):
        self.messages.append({
                    "role": "user",
                    "content": input_str
                })
        self.db.insert_message(cid=self.cid, role="user", content=input_str)
        
        answer = get_response(self.messages)["message"]["content"]
        self.messages.append({
            "role" : "assistant",
            "content" : answer
        })
        self.db.insert_message(cid=self.cid, role="assistant", content=answer)
        return answer

    def update_system_prompt(self, prompt):
        self.db.update_system_prompt(self.cid, prompt)
        if self.messages and self.messages[0]["role"] == "system":
            if prompt is None:
                self.messages.pop(0)
            else:
                self.messages[0]["content"] = prompt
        elif prompt is not None:
            self.messages.insert(0, {
                "role": "system",
                "content": prompt
            })
    