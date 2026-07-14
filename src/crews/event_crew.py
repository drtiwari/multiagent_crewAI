"""
src/crews/event_crew.py

This module contains the definition of the EventCrew class.
The EventCrew is a multi-agent crew that automates event planning,
including finding venues, logistics, and marketing.
"""

from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from pydantic import BaseModel
from crewai_tools import ScrapeWebsiteTool
from src.tools import DuckDuckGoSearchTool
from src.llm import get_default_llm

class VenueDetails(BaseModel):
    """Pydantic model for venue details output."""
    name: str
    address: str
    capacity: int
    booking_status: str

@CrewBase
class EventCrew():
    """
    EventCrew class to coordinate the event planning workflow.
    Automatically loads configuration YAMLs and collects agent and task methods.
    """

    agents_config: dict = 'config/event_agents.yaml' # type: ignore
    tasks_config: dict = 'config/event_tasks.yaml' # type: ignore

    agents: list[Agent]
    tasks: list[Task]
    
    def __init__(self, llm=None) -> None:
        """
        Initializes the EventCrew with a central LLM instance.

        Args:
            llm (Optional[LLM]): The LLM instance to be used by agents. Defaults to local qwen2.5:7b.
        """
        self.llm = llm or get_default_llm()
        self.search_tool = DuckDuckGoSearchTool()
        self.scrape_tool = ScrapeWebsiteTool()

    @agent
    def venue_coordinator(self) -> Agent:
        """
        Creates the Venue Coordinator agent.

        Returns:
            Agent: The Venue Coordinator agent instance.
        """
        return Agent( # type: ignore
            config=self.agents_config['venue_coordinator'],
            tools=[self.search_tool, self.scrape_tool],
            verbose=True,
            llm=self.llm
        )

    @agent
    def logistics_manager(self) -> Agent:
        """
        Creates the Logistics Manager agent.

        Returns:
            Agent: The Logistics Manager agent instance.
        """
        return Agent( # type: ignore
            config=self.agents_config['logistics_manager'],
            tools=[self.search_tool, self.scrape_tool],
            verbose=True,
            llm=self.llm
        )

    @agent
    def marketing_communications_agent(self) -> Agent:
        """
        Creates the Marketing and Communications Agent.

        Returns:
            Agent: The Marketing and Communications Agent instance.
        """
        return Agent( # type: ignore
            config=self.agents_config['marketing_communications_agent'],
            tools=[self.search_tool, self.scrape_tool],
            verbose=True,
            llm=self.llm
        )

    @task
    def venue_task(self) -> Task:
        """
        Creates the venue task.

        Returns:
            Task: The venue task instance.
        """
        return Task( # type: ignore
            config=self.tasks_config['venue_task'],
            agent=self.venue_coordinator(), # type: ignore
            human_input=True,
            output_file="outputs/venue_details_{event_topic}.json"
        )

    @task
    def logistics_task(self) -> Task:
        """
        Creates the logistics task.

        Returns:
            Task: The logistics task instance.
        """
        return Task( # type: ignore
            config=self.tasks_config['logistics_task'],
            agent=self.logistics_manager(), # type: ignore
            human_input=True
        )

    @task
    def marketing_task(self) -> Task:
        """
        Creates the marketing task.

        Returns:
            Task: The marketing task instance.
        """
        return Task( # type: ignore
            config=self.tasks_config['marketing_task'],
            agent=self.marketing_communications_agent(), # type: ignore
            output_file="outputs/marketing_report_{event_topic}.md"
        )

    @crew
    def crew(self) -> Crew:
        """
        Creates and returns the Event Crew object.

        Returns:
            Crew: The Crew object configured to run processing.
        """
        return Crew(
            agents=self.agents,  # type: ignore # Automatically collected by @CrewBase
            tasks=self.tasks,    # Automatically collected by @CrewBase
            process=Process.sequential,
            verbose=True
        )
