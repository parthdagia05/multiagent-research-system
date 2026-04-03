"""Task definitions for the research crew."""

from crewai import Task, Agent


def create_research_task(agent: Agent, topic: str) -> Task:
    """Create the research task."""
    return Task(
        description=(
            f"Conduct thorough research on the following topic: '{topic}'\n\n"
            "Your research should:\n"
            "1. Search for the most recent and relevant information\n"
            "2. Gather at least 5-7 key findings with supporting data\n"
            "3. Include statistics, market data, and expert opinions where available\n"
            "4. Note the source for each finding\n"
            "5. Cover different angles: market size, trends, key players, "
            "challenges, and future outlook\n\n"
            "Focus on credible sources: industry reports, news outlets, "
            "research papers, and official statistics."
        ),
        expected_output=(
            "A structured set of research notes containing:\n"
            "- 5-7 key findings, each with supporting data and source URL\n"
            "- Key statistics and numbers\n"
            "- Notable expert quotes or opinions\n"
            "- A list of all sources consulted"
        ),
        agent=agent,
    )


def create_analysis_task(agent: Agent, topic: str) -> Task:
    """Create the analysis task."""
    return Task(
        description=(
            f"Analyze the research findings about '{topic}' provided by the "
            "Research Analyst.\n\n"
            "Your analysis should:\n"
            "1. Identify 3-5 major trends emerging from the research\n"
            "2. Evaluate business opportunities related to these trends\n"
            "3. Assess risks and challenges that stakeholders should be aware of\n"
            "4. Provide strategic recommendations based on the evidence\n"
            "5. Highlight any gaps in the research or areas needing further investigation\n\n"
            "Be objective and balanced. Support each insight with evidence from "
            "the research findings."
        ),
        expected_output=(
            "A structured analysis containing:\n"
            "- Trends: 3-5 identified trends with supporting evidence\n"
            "- Opportunities: Business opportunities with potential impact assessment\n"
            "- Risks & Challenges: Key risks with likelihood and impact evaluation\n"
            "- Recommendations: 3-5 actionable strategic recommendations\n"
            "- Knowledge Gaps: Areas requiring further research"
        ),
        agent=agent,
    )


def create_report_task(agent: Agent, topic: str) -> Task:
    """Create the report writing task."""
    return Task(
        description=(
            f"Write a professional research report on '{topic}' using the "
            "analysis provided by the Business Analyst.\n\n"
            "The report MUST follow this exact markdown structure:\n\n"
            f"# Research Report: {topic}\n"
            "*Generated on: [today's date]*\n"
            "*Agents: Research Analyst, Business Analyst, Report Writer*\n\n"
            "## Executive Summary\n"
            "[2-3 paragraph summary of key findings and recommendations]\n\n"
            "## Key Findings\n"
            "[Numbered list of major findings with brief descriptions]\n\n"
            "## Detailed Analysis\n"
            "### Trends\n"
            "[Discussion of identified trends]\n\n"
            "### Opportunities\n"
            "[Business opportunities identified]\n\n"
            "### Risks & Challenges\n"
            "[Key risks and challenges]\n\n"
            "## Recommendations\n"
            "[Numbered, actionable recommendations]\n\n"
            "## Sources\n"
            "[List of all sources referenced]\n\n"
            "After writing the report, use the 'Save Report to File' tool to "
            "save it. Pass the COMPLETE report content to the tool."
        ),
        expected_output=(
            "A complete, professional markdown report following the specified "
            "structure, saved to the output directory. The report should be "
            "comprehensive yet concise, suitable for CXO-level readers."
        ),
        agent=agent,
    )
