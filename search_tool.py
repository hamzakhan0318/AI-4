"""Free web search using DDGS (the new name of duckduckgo-search)."""
from ddgs import DDGS


def search_web(topic: str, max_results: int = 6) -> list[dict]:
    """Return a list of results, each with a title, url and short snippet."""
    results = DDGS(timeout=15).text(topic, max_results=max_results, backend="auto")
    return [
        {
            "title": r.get("title", ""),
            "url": r.get("href", ""),
            # Short snippets keep us inside Groq's free token limit
            "snippet": r.get("body", "")[:350],
        }
        for r in results
    ]
