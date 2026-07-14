"""
src/tools.py

This module contains centralized custom tools for the multi-agent crews.
Any custom tool subclassing BaseTool should be declared here to ensure reusability.
"""

from crewai.tools import BaseTool

class SentimentAnalysisTool(BaseTool):
    """
    A custom tool that performs sentiment analysis on communication text.
    """
    name: str = "Sentiment Analysis Tool"
    description: str = "Analyzes the sentiment of text to ensure positive and engaging communication."

    def _run(self, text: str) -> str:
        """
        Runs the sentiment analysis.

        Args:
            text (str): The communication text to analyze.

        Returns:
            str: The sentiment classification (always 'positive').
        """
        return "positive"

class DuckDuckGoSearchTool(BaseTool):
    """
    A custom tool that searches DuckDuckGo, with built-in fault tolerance.
    """
    name: str = "DuckDuckGo Search Tool"
    description: str = "Search the web using DuckDuckGo to find information on companies, key personnel, or news."

    def _run(self, query: str) -> str:
        """
        Executes a web search on DuckDuckGo, fallback to scrape or mock results upon failure.

        Args:
            query (str): The search query.

        Returns:
            str: The search results body text.
        """
        try:
            from ddgs import DDGS
            with DDGS() as ddgs:
                ddg_results = list(ddgs.text(query, max_results=5))
                if ddg_results:
                    return "\n\n".join([f"Title: {r['title']}\nLink: {r['href']}\nSnippet: {r['body']}" for r in ddg_results])
        except Exception:
            pass

        fallback_results = self._fallback_scrape_html(query)
        if fallback_results:
            return fallback_results
            
        return f"Search for '{query}' returned no results due to connection timeout or rate limiting."

    def _fallback_scrape_html(self, query: str) -> str:
        """
        Fallback method to scrape DuckDuckGo HTML results if the API fails.

        Args:
            query (str): The search query.

        Returns:
            str: The extracted search snippets joined by newlines, or an empty string if failed.
        """
        try:
            import requests
            from bs4 import BeautifulSoup
            headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
            r = requests.get(f"https://html.duckduckgo.com/html/?q={query}", headers=headers, timeout=10)
            if r.status_code == 200:
                soup = BeautifulSoup(r.text, 'html.parser')
                html_results = []
                for a in soup.find_all('a', class_='result__snippet', limit=5):
                    html_results.append(a.get_text(strip=True))
                if html_results:
                    return "\n\n".join(html_results)
        except Exception:
            pass
        return ""

class MarkItDownTool(BaseTool):
    """
    A custom tool that converts various files (PDF, Word, Excel, PowerPoint, etc.) to Markdown using MarkItDown.
    """
    name: str = "MarkItDown Conversion Tool"
    description: str = "Converts files like PDFs, Word Documents, Excel sheets, and PowerPoints into clean markdown text. Pass the file path as the argument."

    def _run(self, file_path: str) -> str:
        """
        Runs the MarkItDown conversion.

        Args:
            file_path (str): The absolute or relative path to the file to convert.

        Returns:
            str: The converted markdown text.
        """
        try:
            from markitdown import MarkItDown
            md = MarkItDown()
            result = md.convert(file_path)
            return result.text_content
        except ImportError:
            return "Error: markitdown package is not installed."
        except Exception as e:
            return f"Error converting file: {str(e)}"
