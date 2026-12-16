# Search Agent

A LangGraph research agent that uses Groq for chat completions and Google Serper for web search. The project exposes the agent through both the LangGraph development server and a FastAPI/LangServe API.

## Project files

- `agents.py` defines the Google search tool and LangGraph agent.
- `langgraph.json` configures the graph entry point and `.env` file for LangGraph.
- `fastapi_api.py` exposes a health endpoint and LangServe routes.
- `test.json` is an example request body for invoking the agent.
- `.env` contains local API credentials; do not commit it or share its values.

## Setup

Run these commands from this folder in PowerShell. Activate the virtual environment you intend to use first. For the workspace-level environment used during development:

```powershell
& ..\..\env\Scripts\Activate.ps1
python -m pip install "langgraph-cli[inmem]" langchain langchain-groq langchain-community google-search-results langserve "fastapi[standard]" sse-starlette python-dotenv
```

Create or update `.env` with your own credentials:

```dotenv
GROQ_API_KEY=your_groq_api_key
SERPER_API_KEY=your_serper_api_key
```

Keep the real values private. `GROQ_API_KEY` is used by the chat model; `SERPER_API_KEY` is used when the Google search tool runs.

## Run with LangGraph

From this folder, with the virtual environment active:

```powershell
langgraph dev
```

If PowerShell cannot find the command, invoke it using the workspace environment directly:

```powershell
& ..\..\env\Scripts\langgraph.exe dev
```

The graph is configured as `agent` in `langgraph.json`. The CLI prints the local server address when it starts.

## Run with FastAPI

From this folder, with the virtual environment active:

```powershell
fastapi dev fastapi_api.py --host 127.0.0.1 --port 8000
```

Then open `http://127.0.0.1:8000/docs` to try the API. The root health check is `GET /`; the LangServe invocation endpoint is `POST /search-agent/invoke`.

Example request body for `/search-agent/invoke`:

```json
{
  "input": {
    "messages": [
      {
        "type": "human",
        "content": "What are the latest developments in renewable energy?"
      }
    ]
  },
  "config": {},
  "kwargs": {}
}
```

The agent may call Google search depending on the question, so both credentials must be configured for full operation.
