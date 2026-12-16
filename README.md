# GENAI_series

A learning workspace for building generative-AI applications with LangChain, LangGraph, retrieval-augmented generation (RAG), and model-provider integrations.

## Repository layout

- `Apps/` contains numbered Python examples for Q&A, Google search, Groq, SQL, RAG, and LangGraph.
- `Apps/serach_agent/` contains a LangGraph search agent, its FastAPI/LangServe API, and project-specific run instructions in its README.
- `notebooks/` contains the lesson notebooks, a `blog_generator_agent/` example, and the notebook dependency list.
- `data/` contains local documents and other data used by examples; data files are excluded from the published repository.
- SQLite databases and generated vector stores are local data and are excluded from Git.

## Python setup

Use a virtual environment. For example, from PowerShell at the workspace root, activate the existing `env` directory and install notebook dependencies:

```powershell
& .\env\Scripts\Activate.ps1
python -m pip install -r notebooks\requirements.txt
```

Open notebooks in VS Code or Jupyter using that environment. Some examples require additional packages or external model/search services; install those in the same environment before running the relevant example.

## Search agent

The search-agent folder has separate dependencies. From the workspace root, install them into the active environment:

```powershell
python -m pip install "langgraph-cli[inmem]" langchain langchain-groq langchain-community google-search-results langserve "fastapi[standard]" sse-starlette python-dotenv
```

Create `Apps/serach_agent/.env` with your own credentials:

```dotenv
GROQ_API_KEY=your_groq_api_key
SERPER_API_KEY=your_serper_api_key
```

Never put real keys in source code, notebooks, documentation, or shared screenshots. `.env` files are ignored by Git in this workspace. If a key has already been shared or committed, revoke it with its provider and create a replacement.

Run the LangGraph development server from the search-agent folder:

```powershell
Set-Location Apps\serach_agent
langgraph dev
```

To run the FastAPI/LangServe API instead:

```powershell
fastapi dev fastapi_api.py --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000/docs` for the FastAPI interactive documentation. The health endpoint is `GET /`, and the agent invocation endpoint is `POST /search-agent/invoke`.

## Credentials and local files

Root and app-level `.env` files are for local configuration only. Keep real credentials out of Git; use placeholder values in examples. The workspace `.gitignore` excludes `.env` files, virtual environments, bytecode caches, local datasets, and generated databases.
