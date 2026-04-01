import json
import os
from datetime import datetime

def save_node(state: dict) -> dict:
    """Node 5: Save the final blog post as a JSON file."""
    os.makedirs("blogs", exist_ok=True)

    timestamp  = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_title = "".join(
        c for c in state.get("blog_title", "untitled")
        if c.isalnum() or c in " _-"
    )[:40].strip().replace(" ", "_")

    filename = f"blogs/{timestamp}_{safe_title}.json"

    blog_data = {
        "title":      state.get("blog_title", "Untitled"),
        "tags":       state.get("blog_tags", []),
        "content":    state.get("blog_content", ""),
        "word_count": state.get("word_count", 0),
        "topic":      state.get("topic", ""),
        "blog_style": state.get("blog_style", "informative"),
        "model":      os.getenv("OLLAMA_MODEL", "llava:latest"),
        "sources": [
            {"title": s.get("title", ""), "url": s.get("url", "")}
            for s in state.get("sources", [])
        ],
        "quality_passed": state.get("quality_passed", False),
        "retry_count":    state.get("retry_count", 0),
        "created_at":     datetime.now().isoformat(),
    }

    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(blog_data, f, indent=2, ensure_ascii=False)
        print(f"\n[save_node] Blog saved → {filename}")
        return {**state, "saved_path": filename, "error": None}

    except Exception as e:
        print(f"[save_node] ERROR saving file: {e}")
        return {**state, "saved_path": None, "error": str(e)}