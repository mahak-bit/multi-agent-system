# Multi-Agent System

A small orchestrated team of specialized AI agents — a **Researcher**, a **Writer**, and
a **Reviewer** — that collaborate on a single task, each with its own role, system prompt,
and responsibility. An **Orchestrator** coordinates the hand-offs between them, including
a feedback loop: if the Reviewer isn't satisfied, the Writer revises before the final
result is returned.

This is a from-scratch implementation of the "agentic AI" pattern that frameworks like
CrewAI or AutoGen wrap in abstractions — built here with plain Python so every hand-off
is visible and explainable.

## How it works

```
        ┌──────────────┐
 Task → │ Orchestrator │
        └──────┬───────┘
               │
     1. ┌──────▼───────┐
        │  Researcher  │  gathers facts / context on the topic
        └──────┬───────┘
               │ findings
     2. ┌──────▼───────┐
        │    Writer    │  drafts a response using the research
        └──────┬───────┘
               │ draft
     3. ┌──────▼───────┐
        │   Reviewer   │  checks the draft for accuracy & clarity
        └──────┬───────┘
               │
      approved?│  no → back to Writer with feedback (up to 2 rounds)
               │  yes
               ▼
          Final Answer
```

Each agent is just a Claude call with a distinct **system prompt** defining its role —
the "multi-agent" behavior comes from how the Orchestrator sequences and passes messages
between them, not from any special framework.

## Setup

```bash
git clone <your-repo-url>
cd multi-agent-system
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # then paste your ANTHROPIC_API_KEY into .env
```

## Usage

```bash
python main.py "Explain why the sky is blue in a way a 10-year-old would understand"
```

Add `--verbose` to watch each agent's output as it moves through the pipeline:

```bash
python main.py "Write a short pitch for a coffee subscription startup" --verbose
```

## Web app

The same pipeline is also exposed over HTTP via a small Flask app (`api/index.py`) with a
one-page UI, deployable on Vercel as a Python serverless function.

Run it locally:

```bash
pip install -r requirements.txt
flask --app api.index run --debug
```

Then open `http://127.0.0.1:5000`, or call it directly:

```bash
curl -X POST http://127.0.0.1:5000/api/run \
  -H "Content-Type: application/json" \
  -d '{"task": "Explain why the sky is blue in a way a 10-year-old would understand"}'
```

### Deploying to Vercel

1. Import this repo in Vercel (or run `vercel` from the `multi-agent-system/` directory).
2. In the project's Environment Variables, set `ANTHROPIC_API_KEY` to your key.
3. Deploy — `vercel.json` points Vercel at `api/index.py` via `@vercel/python`.

Each request runs the full Researcher → Writer → Reviewer pipeline (up to 5 sequential
Claude calls when a revision round is needed), so it can take a while; the deployed
function is configured for a longer execution window to accommodate that.

## Testing

```bash
pip install -r requirements-dev.txt
pytest
```

Tests mock every Claude API call, so no `ANTHROPIC_API_KEY` is required to run them —
they cover the reviewer's verdict parsing, the orchestrator's revision loop, and the
Flask API's request handling.

## Project structure

```
multi-agent-system/
├── agents/
│   ├── __init__.py
│   ├── base.py           # shared Claude-calling logic
│   ├── researcher.py      # gathers facts/context
│   ├── writer.py          # drafts the response
│   ├── reviewer.py        # critiques and approves/rejects
│   └── orchestrator.py    # sequences the agents, handles revision loop
├── api/
│   └── index.py             # Flask app (CLI pipeline over HTTP, Vercel entry point)
├── tests/                    # pytest suite, all Claude calls mocked
├── main.py                 # CLI entry point
├── vercel.json
├── requirements.txt
├── requirements-dev.txt
├── .env.example
└── README.md
```

## Why this is a good GitHub project

- Multi-agent orchestration is the direction most "agentic AI" products are heading —
  this shows you understand the coordination pattern, not just a single prompt-response
- The revision loop (Reviewer → Writer → Reviewer) demonstrates handling feedback and
  iteration, not just a linear pipeline
- Clean separation of concerns (each agent is one file, one responsibility) is exactly
  the kind of code structure that reads well in a technical interview

## Extending it

- Add a fourth agent (e.g., a Fact-Checker that runs web searches before the Reviewer)
- Let agents run in parallel where there's no dependency between them
- Add a simple web UI (Streamlit) showing each agent's output as it happens
- Persist conversation state so the same agent team can handle multi-turn tasks
