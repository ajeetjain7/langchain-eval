from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()
model = init_chat_model(model="google_genai:gemini-2.5-flash")

#response = model.invoke("tell me best team in free fire esports in a single line")
#print(response.text)