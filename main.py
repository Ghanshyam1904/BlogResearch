import os
import json
from dotenv import load_dotenv

load_dotenv()

from graph import build_graph


BANNER = """
╔══════════════════════════════════════════════╗
║        Agentic AI Research Blog              ║
║        Powered by LangGraph + Ollama         ║
╚══════════════════════════════════════════════╝"""


def run_agent(
    topic:  str,
    depth:  str = "advanced",
    style:  str = "informative",
) -> dict:

    print(BANNER)
    print(f"  Model : {os.getenv('OLLAMA_MODEL', 'llava:latest')}")
    print(f"  Topic : {topic}")
    print(f"  Depth : {depth}")
    print(f"  Style : {style}")
    print("─" * 50)

    app = build_graph()

    initial_state = {
        "topic":          topic,
        "search_depth":   depth,
        "blog_style":     style,
        "sources":        [],
        "tavily_answer":  None,
        "analysis":       None,
        "blog_title":     None,
        "blog_tags":      [],
        "blog_content":   None,
        "word_count":     0,
        "quality_passed": False,
        "retry_count":    0,
        "error":          None,
        "saved_path":     None,
    }

    final_state = app.invoke(initial_state)

    print("\n" + "═" * 50)
    print("✅  PIPELINE COMPLETE")
    print("═" * 50)
    print(f"  Title   : {final_state.get('blog_title')}")
    print(f"  Tags    : {', '.join(final_state.get('blog_tags', []))}")
    print(f"  Words   : {final_state.get('word_count')}")
    print(f"  Quality : {'PASSED' if final_state.get('quality_passed') else 'FORCED'}")
    print(f"  Retries : {final_state.get('retry_count', 0)}")
    print(f"  Saved   : {final_state.get('saved_path')}")

    if final_state.get("error"):
        print(f"  Error   : {final_state['error']}")

    # ── Print a preview of the blog ──────────────────────────────
    content = final_state.get("blog_content", "")
    if content:
        preview = " ".join(content.split()[:60])
        print(f"\n── Preview ──\n{preview}...\n")

    return final_state


if __name__ == "__main__":
    # ── Change these to whatever you want ───────────────────────
    run_agent(
        topic = "How large language models work",
        depth = "advanced",   # basic | advanced | deep
        style = "explainer",  # informative | editorial | explainer | news
    )