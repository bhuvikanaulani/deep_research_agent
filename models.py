import os
from dotenv import load_dotenv
from openai import AsyncOpenAI
from agents import OpenAIChatCompletionsModel, set_tracing_disabled

load_dotenv(override=True)   # harmless on Hugging Face, where there is no .env

gemini_client = AsyncOpenAI(
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    api_key=os.getenv("GOOGLE_API_KEY"),
)
set_tracing_disabled(True)   # tracing needs an OpenAI key

# MODEL_NAME = os.getenv("MODEL_NAME", "gemini-3.1-flash-lite")  # confirm the name in AI Studio
MODEL_NAME = OpenAIChatCompletionsModel(model="gemini-3.1-flash-lite", openai_client=gemini_client)