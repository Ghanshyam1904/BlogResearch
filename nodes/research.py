import os
from tavily import TavilyClient

def research_node(state: dict) -> dict:
    """Node 1: Search the web using Tavily."""
    client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

    depth = "advanced" if state.get("search_depth") == "advanced" else "basic"
    max_results = {
        "basic":    3,
        "advanced": 7,
        "deep":     12,
    }.get(state.get("search_depth", "advanced"), 7)

    print(f"\n[research_node] Searching Tavily for: '{state['topic']}'")
    print(f"[research_node] depth={depth} | max_results={max_results}")

    try:
        response = client.search(
            query=state["topic"],
            search_depth=depth,
            include_answer=True,
            max_results=max_results,
        )

        sources = response.get("results", [])
        answer  = response.get("answer", "")

        print(f"[research_node] Found {len(sources)} sources")
        for i, s in enumerate(sources, 1):
            print(f"  [{i}] {s.get('url', 'n/a')[:70]}")

        return {
            **state,
            "sources":       sources,
            "tavily_answer": answer,
            "error":         None,
        }

    except Exception as e:
        print(f"[research_node] ERROR: {e}")
        return {
            **state,
            "sources":       [],
            "tavily_answer": "",
            "error":         str(e),
        }