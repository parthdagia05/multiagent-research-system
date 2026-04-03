"""Custom tools for the research crew."""

import os
from datetime import datetime

from crewai.tools import tool
from config.settings import OUTPUT_DIR, USE_SERPER


def get_search_tool():
    """Return the appropriate search tool based on available API keys."""
    if USE_SERPER:
        return _serper_web_search
    return _ddg_web_search


@tool("web_search")
def _serper_web_search(search_query: str) -> str:
    """Search the web for information about any topic. Returns relevant results with titles, snippets, and source URLs."""
    import requests
    from config.settings import SERPER_API_KEY

    response = requests.post(
        "https://google.serper.dev/search",
        headers={"X-API-KEY": SERPER_API_KEY, "Content-Type": "application/json"},
        json={"q": search_query, "num": 8},
    )
    response.raise_for_status()
    data = response.json()

    output = []
    for r in data.get("organic", []):
        output.append(f"**{r.get('title', '')}**\n{r.get('snippet', '')}\nSource: {r.get('link', '')}\n")

    return "\n".join(output) if output else f"No results found for: {search_query}"


@tool("web_search")
def _ddg_web_search(search_query: str) -> str:
    """Search the web for information about any topic. Returns relevant results with titles, snippets, and source URLs."""
    from duckduckgo_search import DDGS

    with DDGS() as ddgs:
        results = list(ddgs.text(search_query, max_results=8))

    if not results:
        return f"No results found for: {search_query}"

    output = []
    for r in results:
        output.append(f"**{r['title']}**\n{r['body']}\nSource: {r['href']}\n")

    return "\n".join(output)


@tool("save_report_to_file")
def save_report_tool(content: str, filename: str = "report.md") -> str:
    """Save the final report content to a markdown file in the output directory."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    if filename == "report.md":
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"report_{timestamp}.md"

    filepath = os.path.join(OUTPUT_DIR, filename)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

    return f"Report saved successfully to: {filepath}"
