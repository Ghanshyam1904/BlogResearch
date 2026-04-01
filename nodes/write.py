import re
from langchain_core.messages import SystemMessage, HumanMessage
from llm_config import get_llm

STYLE_GUIDE = {
    "informative": "a well-structured, technical and informative article for professionals",
    "editorial":   "an editorial opinion piece with a strong voice and personal perspective",
    "explainer":   "a beginner-friendly explainer with clear sections and real-world analogies",
    "news":        "a news-style article following the inverted pyramid structure",
}

def write_node(state: dict) -> dict:
    """Node 3: Generate the full blog post using Ollama."""
    llm    = get_llm(temperature=0.8)
    style  = STYLE_GUIDE.get(state.get("blog_style", "informative"), STYLE_GUIDE["informative"])
    retry  = state.get("retry_count", 0)

    print(f"\n[write_node] Writing blog post (attempt {retry + 1})...")

    system_prompt = """You are an expert blog writer. 
You MUST follow the exact output format given. 
Do NOT add any preamble, explanation, or text before TITLE:
Start your response directly with TITLE:"""

    user_prompt = f"""Write {style} about the topic: "{state['topic']}"

RESEARCH INSIGHTS:
{state.get('analysis', 'No analysis available.')}

ADDITIONAL CONTEXT:
{state.get('tavily_answer', 'No additional context.')}

YOU MUST USE EXACTLY THIS FORMAT — start with TITLE: on the very first line:

TITLE: [write a compelling title here]
TAGS: [tag1, tag2, tag3, tag4, tag5]
CONTENT:
[Write the complete blog post here. Requirements:
- Minimum 400 words
- Use ## for main headings, ### for subheadings  
- Include an introduction, 3-4 body sections, and a conclusion
- Be engaging, informative, and well-structured
- Do not repeat the title inside the content]"""

    try:
        response = llm.invoke([
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt),
        ])
        text = response.content.strip()

        # --- Parse structured output ---
        title_match   = re.search(r"TITLE:\s*(.+)",        text)
        tags_match    = re.search(r"TAGS:\s*(.+)",         text)
        content_match = re.search(r"CONTENT:\s*\n([\s\S]+)", text)

        title = (
            title_match.group(1).strip()
            if title_match
            else state["topic"]
        )
        tags = (
            [t.strip() for t in tags_match.group(1).split(",")]
            if tags_match
            else ["AI", "Research", "Technology"]
        )
        content = (
            content_match.group(1).strip()
            if content_match
            else text  # fallback: use full response
        )

        word_count = len(content.split())
        print(f"[write_node] Title   : {title}")
        print(f"[write_node] Tags    : {tags}")
        print(f"[write_node] Words   : {word_count}")

        return {
            **state,
            "blog_title":   title,
            "blog_tags":    tags,
            "blog_content": content,
            "word_count":   word_count,
            "error":        None,
        }

    except Exception as e:
        print(f"[write_node] ERROR: {e}")
        return {
            **state,
            "blog_title":   state["topic"],
            "blog_tags":    ["AI"],
            "blog_content": "",
            "word_count":   0,
            "error":        str(e),
        }