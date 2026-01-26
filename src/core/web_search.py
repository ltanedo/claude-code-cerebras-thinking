"""Web search module using DuckDuckGo Search (DDGS)."""

import logging
from ddgs import DDGS

logger = logging.getLogger(__name__)


def perform_web_search(query: str, max_results: int = 10) -> str:
    """
    Perform a web search using DuckDuckGo.
    
    Args:
        query: The search query string.
        max_results: Maximum number of results to return.
        
    Returns:
        Formatted string with search results.
    """
    ddgs = DDGS()
    try:
        logger.info(f"Performing web search for: {query}")
        results = ddgs.text(query=query, max_results=max_results)
        
        if not results:
            return "No results found."
        
        formatted = []
        sources = []
        
        for r in results:
            title = r.get("title", "No title")
            href = r.get("href", "")
            body = r.get("body", "")
            formatted.append(f"**{title}**\n{body}")
            if href:
                sources.append(f"- [{title}]({href})")
        
        result_text = "\n\n".join(formatted)
        sources_text = "\n".join(sources)
        
        return f"{result_text}\n\n**Sources:**\n{sources_text}"
        
    except Exception as e:
        logger.error(f"Web search error: {e}")
        return f"Web search error: {e}"
