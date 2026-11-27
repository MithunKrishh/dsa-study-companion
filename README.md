# DSA Study Companion

A document-grounded AI learning assistant for students studying Data Structures and Algorithms (DSA). It answers DSA questions using a small curated knowledge base, cites the source documents, routes calculation/planning requests to custom tools, remembers recent conversation turns, and declines unrelated or unsafe requests.

## Features

- RAG over three original Markdown knowledge-base documents.
- Gemini embeddings and in-memory vector similarity search.
- Answers cite source file names and retrieved chunk identifiers.
- Exact unsupported-answer fallback: `I don't have that information in the documents.`
- LangGraph workflow with `docs`, `tools`, and `decline` routes.
- Follow-up question rewriting using recent chat history.
- Two custom typed Python tools with input validation.
- Visible route, graph path, sources, and tool execution steps.
- Suggested question buttons (the project's extra feature).
- Bring-your-own Gemini API key; no key is stored in the repository.

## Architecture

```text
Student
  |
Streamlit UI (visitor supplies Gemini API key)
  |
Conversation history
  |
LangGraph
  |
Rewrite follow-up -> Route
                    |-- docs -> retrieve chunks -> grounded answer + citations
                    |-- tools -> agent -> custom tool(s) -> answer
                    |-- decline -> polite refusal
  |
Display answer + route + path + sources/tool steps
```

## Tech stack

| Technology | Purpose |
|---|---|
| Python | Application language |
| Streamlit | User interface and deployment |
| Gemini 2.5 Flash | Routing, rewriting, grounded answer generation, and tool-calling agent |
| Gemini Embedding (`gemini-embedding-001`) | Convert document chunks and questions into embeddings |
| LangChain | Prompts, tools, document handling, and vector-store interface |
| LangGraph | Workflow state, routing, agent/tool loop, and execution path |
| InMemoryVectorStore | Similarity search without a separate database |
| pypdf | Optional text-based PDF ingestion |

## Knowledge-base documents and sources

The three Markdown guides are original summaries written for this project. They are not copies of external articles.

| File | Coverage | Further reading / reference |
|---|---|---|
| `knowledge_base/01_dsa_fundamentals.md` | Complexity, arrays, strings, linked lists, stacks, queues, hashing | [OpenDSA](https://opendsa-server.cs.vt.edu/) |
| `knowledge_base/02_searching_sorting_recursion.md` | Linear/binary search, sorting, recursion, backtracking | [VisuAlgo](https://visualgo.net/en) |
| `knowledge_base/03_trees_graphs_dynamic_programming.md` | Trees, traversals, graphs, BFS/DFS, shortest paths, dynamic programming | [CP-Algorithms](https://cp-algorithms.com/) |

The references are recommended further reading; the app's answers are generated from the local files in `knowledge_base/`, not from live web search.

## Run locally (Windows PowerShell)

1. Install Python 3.10 or newer.
2. Open a terminal in the project directory.
3. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

5. Run the app:

   ```powershell
   streamlit run app.py
   ```

6. Open the local Streamlit URL and paste your own Gemini API key in the sidebar. Create a key at [Google AI Studio](https://aistudio.google.com/apikey).

If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in that terminal, then activate again.

## Deploy to Streamlit Community Cloud

1. Create a **public** GitHub repository and upload the contents of this project folder.
2. Confirm `knowledge_base/` and all three Markdown files are committed.
3. Open [Streamlit Community Cloud](https://share.streamlit.io/) and deploy the repository with `app.py` as the entry point.
4. The visitor enters their own Gemini API key in the sidebar. Do not add your key to GitHub or Streamlit secrets.
5. Test the deployed URL in a private/incognito browser window.

## Four example questions

1. **What is the difference between a stack and a queue?** — The knowledge base describes stacks as LIFO and queues as FIFO.
2. **What is the time complexity of binary search?** — The knowledge base states O(log n), and that binary search requires sorted data.
3. **What is a leaf node?** — The knowledge base defines a leaf as a node with no children.
4. **How long will 12 problems take at 25 minutes each, plus 30 minutes revision?** — The practice-time tool calculates 330 minutes (5 hours 30 minutes).

## Safety and limitations

- Every visitor supplies their own Gemini API key. The app does not hardcode a key or intentionally persist it.
- Chat history is held in Streamlit session state and is not stored in a database.
- The vector index is in memory and is rebuilt when the app session/resource cache needs it.
- Tools only calculate or draft text. They do not send messages, delete data, make purchases, or pay money.
- Retrieved document passages are treated as untrusted reference data.
- The docs route is limited to the contents of the local knowledge base. It may return the exact fallback when the documents do not contain the answer.
- This project is an educational companion, not a substitute for official course material or professional advice.
- Gemini model availability, quota, and API behavior can change. If a model name is retired, update the model constants in `graph_core.py` and `rag_core.py`.

## Evaluation

See [`eval.md`](eval.md) for twelve planned test cases, expected routes, answer checks, and the before/after improvement record. Run the tests and fill in observed results before submission.

## Project files

```text
dsa-study-companion/
├── .streamlit/config.toml
├── knowledge_base/
│   ├── 01_dsa_fundamentals.md
│   ├── 02_searching_sorting_recursion.md
│   └── 03_trees_graphs_dynamic_programming.md
├── tests/
│   └── test_tools.py
├── app.py
├── graph_core.py
├── rag_core.py
├── tools.py
├── requirements.txt
├── .gitignore
├── plan.md
├── eval.md
└── README.md
```
