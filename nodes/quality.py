def quality_node(state: dict) -> dict:
    """Node 4: Evaluate blog quality and decide pass/fail."""
    content    = state.get("blog_content", "")
    word_count = state.get("word_count", 0)
    title      = state.get("blog_title", "")
    retry      = state.get("retry_count", 0)

    checks = {
        "word_count_ok":  word_count >= 300,
        "has_title":      bool(title and title.strip()),
        "has_content":    len(content) > 200,
        "has_headings":   "##" in content,
    }

    passed = all(checks.values())

    print(f"\n[quality_node] Quality Report:")
    for check, result in checks.items():
        icon = "✓" if result else "✗"
        print(f"  {icon} {check}: {result}")
    print(f"  → Passed: {passed} | Retries so far: {retry}")

    return {
        **state,
        "quality_passed": passed,
        "retry_count":    retry + (0 if passed else 1),
    }


def route_after_quality(state: dict) -> str:
    """
    Conditional edge router.
    Returns 'save' if quality passed or max retries hit.
    Returns 'write' to retry generation.
    """
    if state["quality_passed"]:
        print("[router] Quality PASSED → moving to save")
        return "save"

    if state.get("retry_count", 0) >= 2:
        print("[router] Max retries reached → forcing save")
        return "save"

    print(f"[router] Quality FAILED → retrying write (attempt {state['retry_count'] + 1})")
    return "write"