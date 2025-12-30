from typing import Optional, List
import requests
import feedparser

from src.modules.schemas.arxiv_result import ArxivResult

BASE_URL = "http://export.arxiv.org/api/query?"


class Crawler:

    def _handle_multiple_words(self, words: List[str]) -> str:
        result = "+".join([w for w in words])
        return result

    def make_query_string(self, title: str, author: Optional[str], max_results: int = 1) -> str:
        query_construction = "search_query="
        title_words = title.split()
        if len(title_words) > 1:
            title_query = self._handle_multiple_words(title_words)
            title_query = f"ti:%22{title_query}%22"
        else:
            title_query = f"ti:{title}"

        author_query = ""
        if author is not None:
            author_words = author.split()
            if len(author_words) > 1:
                author_query = self._handle_multiple_words(author_words)
                author_query = f"+AND+au:%22{author_query}%22"
            else:
                author_query = f"+AND+au:{author}"

        result = f"{query_construction}{title_query}{author_query}&max_results={max_results}"

        return BASE_URL + result

    def crawl(self, title: str, author: Optional[str] = None, max_results: int = 1) -> List[ArxivResult]:
        url = self.make_query_string(title, author, max_results)
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes

        # Parse the XML content using feedparser
        feed = feedparser.parse(response.content)
        entries = feed["entries"]
        results = []
        for entry in entries:
            e_title = entry["title"]
            e_author = [e["name"] for e in entry["authors"]]
            e_summary = entry["summary"]
            e_url = entry["links"][1]["href"]

            result = ArxivResult(
                title=e_title,
                authors=e_author,
                pdf_url=e_url,
                summary=e_summary
            )
            results.append(result)

        return results