import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()  # reads your .env file

MODEL = "openai/gpt-oss-20b"
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
