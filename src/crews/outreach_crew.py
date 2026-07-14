"""
src/crews/outreach_crew.py

This module defines the OutreachCrew class.
It leverages sales and outreach agents to profile high-value leads and draft
personalized outreach messages, incorporating customized tools for search and sentiment.
"""

from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import DirectoryReadTool, FileReadTool
from src.llm import get_default_llm
from src.tools import SentimentAnalysisTool, DuckDuckGoSearchTool

@CrewBase
class OutreachCrew():
    """
    OutreachCrew class to coordinate the lead profiling and personalized outreach workflow.
    """

    agents_config: dict = 'config/outreach_agents.yaml' # type: ignore
    tasks_config: dict = 'config/outreach_tasks.yaml' # type: ignore

    agents: list[Agent]
    tasks: list[Task]

    def __init__(self, llm=None) -> None:
        """
        Initializes the OutreachCrew with a central LLM and custom tools.

        Args:
            llm (Optional[LLM]): The LLM instance to be used by agents. Defaults to local qwen2.5:7b.
        """
        self.llm = llm or get_default_llm()
        self.directory_read_tool = DirectoryReadTool(directory='./inputs/instructions')
        self.file_read_tool = FileReadTool()
        self.search_tool = DuckDuckGoSearchTool()
        self.sentiment_analysis_tool = SentimentAnalysisTool()

    @agent
    def sales_rep_agent(self) -> Agent:
        """
        Creates the Sales Representative agent.

        Returns:
            Agent: The Sales Representative agent instance.
        """
        return Agent( # type: ignore
            config=self.agents_config['sales_rep_agent'],
            allow_delegation=False,
            verbose=True,
            llm=self.llm
        )

    @agent
    def lead_sales_rep_agent(self) -> Agent:
        """
        Creates the Lead Sales Representative agent.

        Returns:
            Agent: The Lead Sales Representative agent instance.
        """
        return Agent( # type: ignore
            config=self.agents_config['lead_sales_rep_agent'],
            allow_delegation=False,
            verbose=True,
            llm=self.llm
        )

    @task
    def lead_profiling_task(self) -> Task:
        """
        Creates the lead profiling task.

        Returns:
            Task: The lead profiling task instance.
        """
        return Task( # type: ignore
            config=self.tasks_config['lead_profiling_task'],
            tools=[self.directory_read_tool, self.file_read_tool, self.search_tool],
            agent=self.sales_rep_agent() # type: ignore
        )

    @task
    def personalized_outreach_task(self) -> Task:
        """
        Creates the personalized outreach task.

        Returns:
            Task: The personalized outreach task instance.
        """
        return Task( # type: ignore
            config=self.tasks_config['personalized_outreach_task'],
            tools=[self.sentiment_analysis_tool, self.search_tool],
            agent=self.lead_sales_rep_agent(), # type: ignore
            output_file="outputs/outreach_campaign_{lead_name}.md"
        )

    @crew
    def crew(self) -> Crew:
        """
        Creates and returns the Outreach Crew.

        Returns:
            Crew: The Crew object configured to run sequential processing.
        """
        return Crew(
            agents=self.agents,  # type: ignore # Automatically collected by @CrewBase
            tasks=self.tasks,    # Automatically collected by @CrewBase
            process=Process.sequential,
            verbose=True
        )
