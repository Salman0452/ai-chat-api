from groq import Groq
import json
from app.config import OPEN_API_KEY, MODEL_NAME, TEMPERATURE
from app.prompts import SYSTEM_PROMPT, build_user_prompt
from app.memory import add_message, get_message_history

client = Groq(api_key=OPEN_API_KEY)

def call_llm(user_id: str, user_message: str):

    add_message(user_id, "user", user_message)

    messages= [{"role": "system", "content": SYSTEM_PROMPT}]
    messages.extend(get_message_history(user_id))

    completion = client.chat.completions.create(
        model= MODEL_NAME,
        temperature= TEMPERATURE,
        messages= messages
    )

    content = completion.choices[0].message.content

    try:
        data = json.loads(content)
        
        if "response" not in data:
            raise ValueError(f"Model response missing 'response' field. Got: {data}")
        
        add_message(user_id, "assistant", data["response"])
        return data
    except json.JSONDecodeError:
        raise ValueError("Model returned invalid JSON")
