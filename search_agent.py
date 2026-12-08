from agents import Agent, WebSearchTool, ModelSettings , function_tool
from dotenv import load_dotenv
import os
from models import MODEL_NAME

load_dotenv(override=True)
# MODEL_NAME = os.getenv("DEFAULT_MODEL_NAME", "gpt-5.4-mini")

INSTRUCTIONS = """
You are a research assistant. Given a search term, you search the web for that term and 
produce a concise summary of the results. The summary must 2-3 paragraphs and less than 300 words.
Capture the main points and be succinct. Reply only with the summary.
"""
from ddgs import DDGS
@function_tool
def web_search(query: str, max_results: int = 3) -> str:
    """Search the web using DuckDuckGo (free, no API key required)."""
    with DDGS() as ddgs:
        results = list(ddgs.text(query, max_results=max_results))
    if not results:
        return "No search results found."
    return "\n\n".join(
        f"[{i}] {r.get('title', '')}\nURL: {r.get('href', '')}\nSnippet: {r.get('body', '')}"
        for i, r in enumerate(results, start=1)
    ) 

settings = ModelSettings(tool_choice="required")
tools = [web_search]

search_agent = Agent(name="Search Agent", instructions=INSTRUCTIONS, tools=tools, model=MODEL_NAME, model_settings=settings)