"""
Cache for storing pending web search tasks.
Allows starting a search in the response converter and retrieving it in the request converter.
"""
import asyncio
from typing import Dict, Optional, Any
import logging

logger = logging.getLogger(__name__)

class SearchCache:
    _instance = None
    _cache: Dict[str, asyncio.Task] = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(SearchCache, cls).__new__(cls)
            cls._instance._cache = {}
        return cls._instance

    def add_task(self, tool_call_id: str, coro) -> None:
        """Add a search task to the cache."""
        logger.info(f"Adding background search task for tool_call_id: {tool_call_id}")
        task = asyncio.create_task(coro)
        self._cache[tool_call_id] = task

    async def get_result(self, tool_call_id: str) -> Optional[str]:
        """Get the result of a search task, waiting if necessary."""
        if tool_call_id in self._cache:
            logger.info(f"Retrieving pre-computed search result for {tool_call_id}")
            try:
                task = self._cache[tool_call_id]
                result = await task
                # Clean up
                del self._cache[tool_call_id]
                return result
            except Exception as e:
                logger.error(f"Error retrieving cached search result: {e}")
                if tool_call_id in self._cache:
                    del self._cache[tool_call_id]
                return None
        return None

search_cache = SearchCache()
