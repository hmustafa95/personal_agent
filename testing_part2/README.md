# Personal Travel Assistant

A command-line travel agency assistant built with Python, an OpenAI-compatible chat API, SQLite, and a local retrieval-augmented generation (RAG) knowledge base. The model can answer conversationally and request registered tools for calculations, travel data, saved preferences, web search, and other tasks.

## What it does

- Keeps conversation messages in memory while the command-line process is running.
- Sends the conversation and tool definitions to the configured chat model.
- Executes model-requested tools and sends their results back to the model for a final response.
- Limits each response to 10 tool-call iterations.
- Reports API token usage after each assistant response.
- Stores travel destinations, user preferences, and user memories in a local SQLite database.
- Provides a RAG pipeline for indexing local documents and retrieving relevant passages with source and page information.

The assistant's travel-specific response instructions are in [`agent/core.py`](agent/core.py). It is instructed not to invent package, hotel, or policy information and to use internal or web search when information needs verification.

## Requirements and setup

Use Python and PowerShell commands from the `testing_part2` directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Create a `.env` file in this directory with the credentials and model settings required by [`agent/config.py`](agent/config.py):

```dotenv
LLM_API_KEY=your_api_key
LLM_BASE_URL=your_openai_compatible_api_base_url
LLM_MODEL=your_model_name
TAVILY_API_KEY=your_tavily_api_key
```

Do not commit real credentials. The repository's `.gitignore` excludes `.env`.

Start the assistant from this directory:

```powershell
python main.py
```

Enter a prompt at `You:`. Type `exit` or `quit` to stop. The chat API settings are loaded at startup; missing required settings raise an error.

## Tools

Tool schemas and implementations are registered in [`agent/tools/__init__.py`](agent/tools/__init__.py). The assistant currently exposes:

| Tool | What it does |
| --- | --- |
| `calculator` | Calculates with `+`, `-`, `*`, `/`, `**`, and `%`. |
| `check_calendar` | Returns placeholder calendar events; it does not connect to a real calendar. |
| `current_time` | Returns the local machine's current date and time. |
| `get_weather` | Looks up a city and current conditions using the Open-Meteo geocoding and forecast APIs. |
| `search_web` | Searches the web with Tavily for current information. |
| `search_database` / knowledge-base search | Retrieves relevant passages from the local RAG index; see the implementation note below. |
| `create_destination`, `delete_destination` | Add or delete a destination in SQLite. |
| `save_preference`, `forget_preference` | Save/update or remove a preference in SQLite. |
| `save_memory`, `load_memory` | Save or retrieve user memories and preferences in SQLite. |

External services are used for the chat model, Tavily web search, and Open-Meteo weather lookup. Weather lookup does not require a key in this code; model and Tavily settings are required.

### Knowledge-base tool implementation note

The knowledge-base tool schema advertises the name `search_knowledge_base`, while the tool dispatcher registers its Python implementation under `search_database`. Because the advertised and registered names differ, a model request for the advertised name may be reported as an unknown tool. Align these names in `agent/tools/search_database.py` and `agent/tools/__init__.py` if you want this tool to run reliably.

## Token usage

The [`Agent`](agent/core.py) tracks prompt, completion, and total tokens reported by each chat API response. The command-line app prints accumulated totals after each assistant response.

- Totals are in-memory and cover the current process only.
- Per-tool totals are recorded only for API responses that request exactly one tool. Ordinary model responses and responses requesting multiple tools are included in overall totals but are not assigned to a single tool.
- `usage_log` retains per-response counts in memory, but the app does not currently display or persist that log.
- The app reports token counts, not API cost.

## SQLite data and SQL behavior

[`agent/database.py`](agent/database.py) creates `travel.db` and these tables:

| Table | Purpose |
| --- | --- |
| `packages` | Example travel packages, seeded when the table is empty. |
| `destinations` | Travel destinations; tool operations can add and delete entries. |
| `preferences` | Key/value user preferences. |
| `memories` | User-provided memory entries with creation timestamps. |

The preference, memory, and destination tools run specific parameterized SQL statements. `load_memory` can list all saved entries or filter them with a text query. There is no general-purpose SQL tool or natural-language query interface for SQLite. In particular, the `search_database` implementation currently searches the RAG knowledge base, not the SQLite `packages` table.

Database and Chroma paths are relative to the current working directory, so run commands from `testing_part2`.

## RAG and document search

The RAG components are in [`rag/`](rag/):

1. [`document_loader.py`](rag/document_loader.py) extracts text from PDF, DOCX, and TXT files. PDF passages retain page numbers.
2. [`chunker.py`](rag/chunker.py) divides text into overlapping chunks, preferring paragraph, sentence, or word boundaries. Defaults are 1,200 characters per chunk and 200 characters of overlap.
3. [`embeddings.py`](rag/embeddings.py) uses `sentence-transformers/all-MiniLM-L6-v2` to produce normalized embeddings.
4. [`vector_store.py`](rag/vector_store.py) stores chunks and vectors in a persistent ChromaDB collection named `travel_knowledge` under `chroma_db`.
5. [`retriever.py`](rag/retriever.py) embeds a query, retrieves the nearest passages, and formats them with source and page metadata for the assistant.

The sample document is under `knowledge_base/raw/`. The scripts in `tests/` demonstrate loading, chunking, embedding, indexing, and retrieving; `test_vector_store.py` is the current example of indexing a document into ChromaDB. Add documents to the appropriate `knowledge_base/raw/` subfolder and adapt that indexing script to process them.

## Testing and examples

The files in `tests/` are runnable demonstration/smoke-test scripts that print results; they are not assertion-based pytest tests. From the `testing_part2` directory, set the project root on `PYTHONPATH` before running a script so imports such as `from rag...` work:

```powershell
$env:PYTHONPATH = (Get-Location).Path
python .\tests\test_loader.py
```

Available scripts:

- `test_loader.py` — extracts and prints text and metadata from the sample PDF.
- `test_chunker.py` — chunks the sample document and prints chunk details.
- `test_embeddings.py` — generates and prints embedding details; the model may need to be downloaded on first use.
- `test_vector_store.py` — indexes the sample PDF and runs a vector search. It writes to the persistent `chroma_db` directory.
- `test_retriever.py` — retrieves and formats passages from the existing ChromaDB index; index the document first if the store is empty.

These scripts access local files and may download a model or update the vector store. Run them individually as needed.
