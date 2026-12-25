from dotenv import load_dotenv
from langchain_groq import ChatGroq
import os

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    raise ValueError("Groq api key not found")

llm = ChatGroq(
    model = "openai/gpt-oss-120b",
    temperature = 0,
    api_key = groq_api_key
)
