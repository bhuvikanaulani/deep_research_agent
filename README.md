# Deep Research Agent

Type in a question and get a detailed research report. Several AI agents work together: one plans what to search, others search the web, and one writes the final report.

**Live demo:** https://huggingface.co/spaces/bhuvikanaulani/deep_research_agent
(The demo runs on a free tier, so it may take a minute to wake up and can hit usage limits.)

## How it works

1. **Planner agent** turns your question into a few search queries. Each query comes with a reason, and the reason is generated first so the query is better thought out. The output is a Pydantic object (structured output).
2. **Search agents** run the searches in parallel using DuckDuckGo and write a short summary of each.
3. **Writer agent** reads all the summaries and writes a long markdown report. It also returns a short summary and some follow-up questions.
4. **Gradio** shows the progress and the final report.

Question -> Planner -> N searches (parallel) -> Writer -> Report

## Tech used

- Python
- OpenAI Agents SDK (agents, structured outputs, function tools)
- Gemini (through the OpenAI-compatible API)
- Pydantic
- DuckDuckGo search (`ddgs`), no API key needed
- Gradio

## Run it locally

1. Clone the repo and install packages:
