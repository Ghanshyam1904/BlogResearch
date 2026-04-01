from typing import TypedDict, List, Optional

class BlogState(TypedDict):
    topic:          str
    search_depth:   str
    blog_style:     str
    sources:        List[dict]
    tavily_answer:  Optional[str]
    analysis:       Optional[str]
    blog_title:     Optional[str]
    blog_tags:      List[str]
    blog_content:   Optional[str]
    word_count:     int
    quality_passed: bool
    retry_count:    int
    error:          Optional[str]
    saved_path:     Optional[str]