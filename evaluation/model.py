import os
from dotenv import load_dotenv
from deepeval.models import GeminiModel

load_dotenv()

eval_model = GeminiModel(
    model="gemini-2.5-flash",
    api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0
)