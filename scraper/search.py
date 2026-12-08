import logging
import time

from ddgs import DDGS
from ddgs.exceptions import DDGSException

logger = logging.getLogger(__name__)


def search_web(query: str, conversation_id: str) -> list[dict]:
    """Prefer Indian English results and try a global search if necessary."""
    for region in ("in-en", "wt-wt"):
        started = time.monotonic()
        try:
            with DDGS(timeout=8) as engine:
                results = list(engine.text(query, region=region, max_results=10))
        except DDGSException as exc:
            logger.warning(
                "DDGS search failed conversation_id=%s region=%s error_type=%s elapsed_ms=%d",
                conversation_id, region, type(exc).__name__, (time.monotonic() - started) * 1000,
            )
            continue
        logger.info(
            "DDGS search completed conversation_id=%s region=%s results=%d elapsed_ms=%d",
            conversation_id, region, len(results), (time.monotonic() - started) * 1000,
        )
        if results:
            return results
    return []
