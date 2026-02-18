import os
from dotenv import load_dotenv

load_dotenv()

OPEN_API_KEY = os.getenv("OPEN_API_KEY")
MODEL_NAME = "llama-3.1-8b-instant"
TEMPERATURE = 0.3