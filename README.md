# ResearchFlow 🔍✍️

> **Agentic AI Research & Blog Generation Pipeline**  
> Powered by LangGraph · Ollama (Local LLM) · Tavily Search API

---

## What is ResearchFlow?

ResearchFlow is a fully local, agentic AI pipeline that autonomously researches any topic on the web, analyzes the sources, and generates a structured, publication-ready blog post — all from a single command. No cloud LLM. No per-token cost. Everything runs on your machine.

```
python main.py
```

That's it. The agent does the rest.

---

## Demo

```
╔══════════════════════════════════════════════╗
║        Agentic AI Research Blog              ║
║        Powered by LangGraph + Ollama         ║
╚══════════════════════════════════════════════╝
  Model : llama3.2
  Topic : How large language models work
  Depth : advanced
  Style : explainer
──────────────────────────────────────────────────
[research_node] Searching Tavily for: 'How large language models work'
[research_node] Found 7 sources
[analyze_node]  Analyzing 7 sources with Ollama...
[write_node]    Writing blog post (attempt 1)...
[quality_node]  ✓ word_count_ok ✓ has_title ✓ has_content ✓ has_headings
[router]        Quality PASSED → moving to save
[save_node]     Blog saved → blogs/20260401_095257_Unlocking_the_Secrets.json
══════════════════════════════════════════════════
✅  PIPELINE COMPLETE  |  554 words  |  0 retries
══════════════════════════════════════════════════
```

---

## Features

- **Fully local LLM** — runs on Ollama (Llama 3.2, Mistral, LLaVA, etc.), no OpenAI or Anthropic key needed
- **Real-time web search** — Tavily API fetches and ranks live sources
- **5-node LangGraph pipeline** — research → analyze → write → quality check → save
- **Agentic retry loop** — if the blog fails quality checks, the agent automatically rewrites it
- **4 blog styles** — informative, editorial, explainer, news article
- **3 search depths** — basic (3 sources), advanced (7), deep (12)
- **Zero cloud cost** — only Tavily search requires an API key (free tier available)
- **Structured output** — each blog saved as a timestamped JSON file with title, tags, content, sources

---

## Tech Stack

| Layer | Technology |
|---|---|
| Agent Orchestration | [LangGraph](https://github.com/langchain-ai/langgraph) |
| Local LLM | [Ollama](https://ollama.com) + Llama 3.2 |
| Web Search | [Tavily Search API](https://tavily.com) |
| LLM Interface | [LangChain-Ollama](https://python.langchain.com/docs/integrations/chat/ollama/) |
| Language | Python 3.10+ |

---

## How It Works — The LangGraph Pipeline

```
User Input (topic)
      ↓
 [GraphState] ── shared memory flowing through all nodes
      ↓
 Node 1: research_node   ── Tavily searches the web, returns 3–12 sources
      ↓
 Node 2: analyze_node    ── Ollama LLM extracts 5 key insights from sources
      ↓
 Node 3: write_node      ── Ollama LLM writes the full blog post
      ↓
 Node 4: quality_node    ── checks word count, headings, title, content length
      ↓
 Conditional Edge ────── PASS → save_node
         └────────────── FAIL → write_node (retry, max 2 times)
      ↓
 Node 5: save_node       ── saves JSON to blogs/ folder
      ↓
     END
```

Every node reads from and writes back to a single `BlogState` TypedDict that flows through the entire graph like a baton. This is the core LangGraph pattern.

---

## Project Structure

```
ResearchFlow/
├── .env                  ← API keys and model config
├── requirements.txt      ← Python dependencies
├── main.py               ← CLI entrypoint
├── state.py              ← BlogState TypedDict (shared graph memory)
├── llm_config.py         ← Ollama ChatOllama shared setup
├── graph.py              ← LangGraph StateGraph assembly
├── nodes/
│   ├── research.py       ← Node 1: Tavily web search
│   ├── analyze.py        ← Node 2: LLM insight extraction
│   ├── write.py          ← Node 3: LLM blog generation
│   ├── quality.py        ← Node 4: quality gate + conditional router
│   └── save.py           ← Node 5: JSON file persistence
└── blogs/                ← output folder (auto-created)
```

---

## Installation

### Prerequisites

- Python 3.10+
- [Ollama](https://ollama.com/download) installed and running
- A [Tavily API key](https://tavily.com) (free tier: 1000 searches/month)

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/researchflow.git
cd researchflow
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Pull an Ollama model

```bash
# Recommended
ollama pull llama3.2

# Or check what you already have
ollama list
```

### 4. Configure environment

Create a `.env` file in the root:

```env
TAVILY_API_KEY=tvly-xxxxxxxxxxxxxxxxxxxxxxxx
OLLAMA_MODEL=llama3.2
OLLAMA_BASE_URL=http://localhost:11434
```

### 5. Start Ollama (keep this terminal open)

```bash
ollama serve
```

### 6. Run the agent

```bash
python main.py
```

---

## Configuration

Edit the bottom of `main.py` to change the topic, depth, and style:

```python
run_agent(
    topic = "The future of quantum computing",
    depth = "advanced",    # basic | advanced | deep
    style = "informative", # informative | editorial | explainer | news
)
```

---

## Blog Styles

| Style | Description |
|---|---|
| `informative` | Technical, well-structured article for professionals |
| `editorial` | Opinion piece with a strong voice and perspective |
| `explainer` | Beginner-friendly with analogies and clear sections |
| `news` | Inverted pyramid structure, journalism style |

---

## Search Depths

| Depth | Sources | Best for |
|---|---|---|
| `basic` | 3 sources | Quick drafts, fast results |
| `advanced` | 7 sources | Balanced quality and speed (default) |
| `deep` | 12 sources | Comprehensive, well-cited articles |

---

## Output Format

Each blog is saved as a JSON file in the `blogs/` folder:

```json
{
  "title": "Unlocking the Secrets of Large Language Models",
  "tags": ["Artificial Intelligence", "Machine Learning", "NLP"],
  "content": "## Introduction\n\nImagine having a supercomputer...",
  "word_count": 554,
  "topic": "How large language models work",
  "blog_style": "explainer",
  "model": "llama3.2",
  "sources": [
    { "title": "What are LLMs?", "url": "https://www.ibm.com/..." }
  ],
  "quality_passed": true,
  "retry_count": 0,
  "created_at": "2026-04-01T09:52:57.123456"
}
```

---

## Supported Ollama Models

| Model | RAM Required | Best For |
|---|---|---|
| `llama3.2` | 4 GB | Best balance — recommended |
| `llama3.1` | 8 GB | Higher quality output |
| `mistral` | 6 GB | Excellent structured output |
| `qwen2.5` | 6 GB | Technical topics |
| `llava` | 5 GB | Works, but vision-focused |
| `phi3` | 3 GB | Low RAM machines |

---

## Requirements

```txt
langgraph
langchain-ollama
langchain-core
tavily-python
python-dotenv
```

---

## Key Concepts

**StateGraph** — LangGraph's core class. You register nodes and edges, then compile into a runnable app.

**BlogState (TypedDict)** — the shared memory object that every node reads from and writes back to. Think of it as the agent's working memory.

**Conditional Edges** — instead of a fixed next node, a Python function inspects the state and dynamically decides where to go next. This is what enables the retry loop.

**Nodes** — plain Python functions that take `state: dict` and return `dict`. No magic, just functions.

---

## License

MIT License — free to use, modify, and distribute.

---

## Author

Built with LangGraph + Ollama + Tavily  
Ghanshyam Patil · [GitHub](https://github.com/yourusername) · [LinkedIn](https://linkedin.com/in/yourusername)

---

> "The best research assistant is one that never sleeps, never forgets to cite sources, and always hits the word count." 🤖