from langgraph.graph import StateGraph, END
from state import BlogState
from nodes.research import research_node
from nodes.analyze  import analyze_node
from nodes.write    import write_node
from nodes.quality  import quality_node, route_after_quality
from nodes.save     import save_node


def build_graph():
    graph = StateGraph(BlogState)

    # ── Register nodes ──────────────────────────────────────────
    graph.add_node("research", research_node)
    graph.add_node("analyze",  analyze_node)
    graph.add_node("write",    write_node)
    graph.add_node("quality",  quality_node)
    graph.add_node("save",     save_node)

    # ── Entry point ──────────────────────────────────────────────
    graph.set_entry_point("research")

    # ── Linear edges ─────────────────────────────────────────────
    graph.add_edge("research", "analyze")
    graph.add_edge("analyze",  "write")
    graph.add_edge("write",    "quality")

    # ── Conditional edge (quality gate) ──────────────────────────
    graph.add_conditional_edges(
        "quality",
        route_after_quality,
        {
            "write": "write",   # retry on fail
            "save":  "save",    # proceed on pass
        }
    )

    # ── Terminal edge ─────────────────────────────────────────────
    graph.add_edge("save", END)

    return graph.compile()