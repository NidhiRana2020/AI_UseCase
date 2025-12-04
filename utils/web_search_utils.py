# utils/web_search_utils.py
import json
import urllib.request
from typing import List

from config.config import settings


def tavily_web_search(query: str, max_results: int = 3) -> str:
    """
    Perform a web search using Tavily.

    Returns a plain-text summary for the LLM to consume.
    """
    if not settings.TAVILY_API_KEY:
        return (
            "Web search is not configured. "
            "Please set TAVILY_API_KEY in your environment or config."
        )

    payload = {
        "api_key": settings.TAVILY_API_KEY,
        "query": query,
        "max_results": max_results,
    }

    data = json.dumps(payload).encode("utf-8")

    req = urllib.request.Request(
        settings.TAVILY_ENDPOINT,
        data=data,
        headers={"Content-Type": "application/json"},
    )

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            body = resp.read().decode("utf-8")
            result = json.loads(body)
    except Exception as exc:
        return "Web search failed: {}".format(exc)

    results: List[dict] = result.get("results", [])
    if not results:
        return "No relevant web results found."

    snippets = []
    for item in results:
        title = item.get("title", "No title")
        content = item.get("content", "")
        url = item.get("url", "")
        snippet = "{}\n{}\n{}".format(title, content, url)
        snippets.append(snippet)

    return "\n\n---\n\n".join(snippets)
