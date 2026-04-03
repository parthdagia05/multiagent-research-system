from crewai import Crew, Process

from config.settings import get_max_rpm
from src.agents import create_research_agent, create_analysis_agent, create_writer_agent
from src.tasks import create_research_task, create_analysis_task, create_report_task


def create_research_crew(topic: str) -> Crew:
    """assemble and return the research crew for the given topic."""
    research_agent = create_research_agent()
    analysis_agent = create_analysis_agent()
    writer_agent = create_writer_agent()

    research_task = create_research_task(research_agent, topic)
    analysis_task = create_analysis_task(analysis_agent, topic)
    report_task = create_report_task(writer_agent, topic)

    crew = Crew(
        agents=[research_agent, analysis_agent, writer_agent],
        tasks=[research_task, analysis_task, report_task],
        process=Process.sequential,
        memory=False,
        verbose=True,
        max_rpm=get_max_rpm(),
    )

    return crew
