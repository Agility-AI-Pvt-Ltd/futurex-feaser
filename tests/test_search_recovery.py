import unittest
from unittest.mock import patch

from ddgs.exceptions import DDGSException

from scraper.search import search_web


class SearchRecoveryTests(unittest.TestCase):
    def test_preferred_region_succeeds(self):
        with patch("scraper.search.DDGS") as ddgs:
            search = ddgs.return_value.__enter__.return_value.text
            search.return_value = [{"href": "https://example.org"}]
            self.assertEqual(search_web("science kits", "test"), search.return_value)
            self.assertEqual(search.call_count, 1)

    def test_no_results_exception_falls_back_to_global(self):
        with patch("scraper.search.DDGS") as ddgs:
            search = ddgs.return_value.__enter__.return_value.text
            results = [{"href": "https://example.org"}]
            search.side_effect = [DDGSException("No results found."), results]
            self.assertEqual(search_web("science kits", "test"), results)
            self.assertEqual([c.kwargs["region"] for c in search.call_args_list], ["in-en", "wt-wt"])

    def test_exhausted_search_returns_empty_list(self):
        with patch("scraper.search.DDGS") as ddgs:
            search = ddgs.return_value.__enter__.return_value.text
            search.side_effect = [[], DDGSException("No results found.")]
            self.assertEqual(search_web("science kits", "test"), [])
