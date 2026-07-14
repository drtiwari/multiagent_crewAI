"""
src/crews/support_crew.py

This module contains the definition of the SupportCrew class.
The SupportCrew is a multi-agent crew that resolves technical customer support
inquiries sequentially using local LLM configuration, declarative configuration files,
and scrape website search tools.
"""

from crewai import Agent, Crew, Process, Task
from crewai_tools import ScrapeWebsiteTool
from crewai.project import CrewBase, agent, crew, task
from src.llm import get_default_llm

@CrewBase
class SupportCrew():
    """
    SupportCrew class to coordinate the technical support inquiry workflow.
    Automatically loads configuration YAMLs and collects agent and task methods.
    """

    agents_config: dict = 'config/support_agents.yaml' # type: ignore
    tasks_config: dict = 'config/support_tasks.yaml' # type: ignore

    agents: list[Agent]
    tasks: list[Task]

    def __init__(self, llm=None) -> None:
        """
        Initializes the SupportCrew with a central LLM instance and ScrapeWebsiteTool.

        Args:
            llm (Optional[LLM]): The LLM instance to be used by agents. Defaults to local qwen2.5:7b.
        """
        self.llm = llm or get_default_llm()
        self.docs_scrape_tool = ScrapeWebsiteTool(
            website_url="https://docs.crewai.com/en/enterprise/guides/kickoff-crew"
        )

    @agent
    def support_agent(self) -> Agent:
        """
        Creates the Senior Support Representative agent.

        Returns:
            Agent: The Senior Support Representative agent instance.
        """
        return Agent( # type: ignore
            config=self.agents_config['support_agent'],
            allow_delegation=False,
            verbose=True,
            llm=self.llm
        )

    @agent
    def qa_agent(self) -> Agent:
        """
        Creates the Support Quality Assurance Specialist agent.

        Returns:
            Agent: The Support Quality Assurance Specialist agent instance.
        """
        return Agent( # type: ignore
            config=self.agents_config['qa_agent'],
            allow_delegation=False,
            verbose=True,
            llm=self.llm
        )

    @task
    def inquiry_resolution(self) -> Task:
        """
        Creates the technical inquiry resolution task, using ScrapeWebsiteTool.

        Returns:
            Task: The inquiry resolution task instance.
        """
        return Task( # type: ignore
            config=self.tasks_config['inquiry_resolution'],
            tools=[self.docs_scrape_tool],
            agent=self.support_agent() # type: ignore
        )

    @task
    def quality_assurance(self) -> Task:
        """
        Creates the support response quality assurance task.

        Returns:
            Task: The quality assurance task instance.
        """
        return Task( # type: ignore
            config=self.tasks_config['quality_assurance'],
            agent=self.qa_agent(), # type: ignore
            output_file="outputs/support_response_{customer}.md"
        )

    @crew
    def crew(self) -> Crew:
        """
        Creates and returns the Support Crew object.

        Returns:
            Crew: The Crew object configured to run sequential processing.
        """
        return Crew(
            agents=self.agents,  # type: ignore # Automatically collected by @CrewBase
            tasks=self.tasks,    # Automatically collected by @CrewBase
            process=Process.sequential,
            verbose=True
        )
