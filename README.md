# Deep Research Agent

Type in a question and get a detailed research report. Several AI agents work together: one plans what to search, others search the web, and one writes the final report.

**Live demo:** https://huggingface.co/spaces/bhuvikanaulani/deep_research_agent

(The demo runs on a free tier, so it may take a minute to wake up and can hit usage limits.)

## How it works

1. **Planner agent** turns your question into a few search queries. Each query comes with a reason, and the reason is generated first so the query is better thought out. The output is a Pydantic object (structured output).
2. **Search agents** run the searches in parallel using DuckDuckGo and write a short summary of each.
3. **Writer agent** reads all the summaries and writes a long markdown report. It also returns a short summary and some follow-up questions.
4. **Gradio** shows the progress and the final report.

```
Question -> Planner -> N searches (parallel) -> Writer -> Report
```

## Tech used

- Python
- OpenAI Agents SDK (agents, structured outputs, function tools)
- Gemini (through the OpenAI-compatible API)
- Pydantic
- DuckDuckGo search (`ddgs`), no API key needed
- Gradio

## Run it locally

1. Clone the repo and install the packages:
   ```
   pip install -r requirements.txt
   ```
2. Get a Gemini API key from Google AI Studio and create a `.env` file:
   ```
   GOOGLE_API_KEY=your-key-here
   HOW_MANY_SEARCHES=3
   ```
3. Start the app:
   ```
   python app.py
   ```

## Notes

- Free Gemini limits apply, so many searches in a short time can fail with a rate limit error.
- The repo includes an email agent (`email_agent.py`) that can send the report by email. It is turned off in the demo, because it would send emails from my own account. To use it, add the email values that `messenger.py` reads to your `.env` and call it from `research_manager.py`.
- Built while following an agentic AI course, then changed to use Gemini and free search.

## What I learned

- Using structured outputs so code can use an LLM's decisions
- Splitting work across specialised agents
- Running async calls in parallel with `asyncio.gather`
- Deploying a Gradio app to Hugging Face Spaces
