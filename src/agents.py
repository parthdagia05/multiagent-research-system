"""Agent definitions for the research crew."""

from crewai import Agent

from config.settings import get_llm
from src.tools import get_search_tool, save_report_tool


def create_research_agent() -> Agent:
    """Create the Senior Research Analyst agent."""
    return Agent(
        role="Senior Research Analyst",
        goal=(
            "Find comprehensive, accurate, and recent information about the "
            "given topic. Gather data from multiple reliable sources and "
            "extract key statistics, trends, and expert opinions."
        ),
        backstory=(
            "You are an expert research analyst with 15+ years of experience "
            "in business intelligence and market research. You excel at finding "
            "reliable sources, cross-referencing data points, and identifying "
            "the most relevant and impactful information. You always cite your "
            "sources and distinguish between facts and opinions. "
            "IMPORTANT: Use at most 3 web searches to stay within rate limits. "
            "Make each search query count by being specific."
        ),
        tools=[get_search_tool()],
        llm=get_llm(),
        verbose=True,
        allow_delegation=False,
        max_iter=5,
    )


def create_analysis_agent() -> Agent:
    """Create the Strategic Business Analyst agent."""
    return Agent(
        role="Strategic Business Analyst",
        goal=(
            "Analyze research findings to identify patterns, evaluate "
            "implications, assess opportunities and risks, and structure "
            "insights into actionable business intelligence."
        ),
        backstory=(
            "You are a seasoned strategic analyst who has advised Fortune 500 "
            "companies and government bodies. You have a keen eye for patterns "
            "in data, can identify emerging trends before they become obvious, "
            "and excel at turning raw research into structured, actionable "
            "insights. You always consider multiple perspectives and provide "
            "balanced analysis."
        ),
        tools=[],
        llm=get_llm(),
        verbose=True,
        allow_delegation=False,
        max_iter=3,
    )


def create_writer_agent() -> Agent:
    """Create the Technical Report Writer agent."""
    return Agent(
        role="Technical Report Writer",
        goal=(
            "Produce a clear, well-structured, professional markdown report "
            "that presents research findings and analysis in a format suitable "
            "for CXO-level stakeholders."
        ),
        backstory=(
            "You are a skilled technical writer who has authored reports for "
            "McKinsey, Deloitte, and World Economic Forum. You know how to "
            "distill complex analysis into clear, compelling narratives with "
            "proper structure. Your reports feature executive summaries that "
            "busy leaders can scan in 2 minutes, followed by detailed sections "
            "for those who want depth."
        ),
        tools=[save_report_tool],
        llm=get_llm(),
        verbose=True,
        allow_delegation=False,
        max_iter=3,
    )
