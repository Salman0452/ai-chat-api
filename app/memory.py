from collections import deque

memory_store = {}

MAX_MESSAGES = 6

def add_message(user_id: str, role: str, content: str):
    if user_id not in memory_store:
        memory_store[user_id] = deque(maxlen=MAX_MESSAGES)
    memory_store[user_id].append({"role": role, "content": content})

def get_message_history(user_id: str):
    return list(memory_store.get(user_id, []))