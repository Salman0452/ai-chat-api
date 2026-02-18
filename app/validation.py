def validate_input(message: str):
    if not message.strip():
        raise ValueError("Message can't be empty")
    
    if len(message) > 2000:
        raise ValueError("Message too long")