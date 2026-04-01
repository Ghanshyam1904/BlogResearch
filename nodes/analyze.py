from langchain_core.messages import HumanMessage
from llm_config import get_llm

def analyze_node(state: dict) -> dict:
    """Node 2: Extract key insights from sources using Ollama."""

    if not state.get("sources"):
        print("[analyze_node] No sources found, skipping analysis.")
        return {**state, "analysis": "No sources available for analysis."}

    llm = get_llm(temperature=0.3)

    sources_text = "\n\n".join([
        f"Source {i+1}: {s.get('url', '')}\n"
        f"Title: {s.get('title', 'N/A')}\n"
        f"Content: {s.get('content', '')[:500]}"
        for i, s in enumerate(state["sources"])
    ])

    prompt = f"""You are a research analyst. Analyze these web sources about "{state['topic']}" and extract key insights.

SOURCES:
{sources_text}

TAVILY SUMMARY:
{state.get('tavily_answer', 'N/A')}

Extract exactly 5 key insights as a numbered list. Each insight should be 1-2 sentences.
Be factual, specific, and concise. Output only the numbered list, nothing else."""

    print(f"\n[analyze_node] Analyzing {len(state['sources'])} sources with Ollama...")

    try:
        response = llm.invoke([HumanMessage(content=prompt)])
        analysis = response.content.strip()
        print(f"[analyze_node] Analysis complete ({len(analysis)} chars)")
        return {**state, "analysis": analysis, "error": None}

    except Exception as e:
        print(f"[analyze_node] ERROR: {e}")
        return {**state, "analysis": "Analysis failed.", "error": str(e)}