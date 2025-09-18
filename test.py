import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")
model = ChatOpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1",
    temperature=0
)

while True:
    user_input = input("User: ")
    if user_input=="exit":
        break
    result=model.invoke(user_input)
    print("Bot:", result.content)