"""
src/crews/job_application_crew.py

This module contains the definition of the JobApplicationCrew class.
The JobApplicationCrew automates tailoring a job applicant's resume and interview prep.
"""

from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import ScrapeWebsiteTool, FileReadTool
from src.tools import DuckDuckGoSearchTool
from src.llm import get_default_llm

@CrewBase
class JobApplicationCrew():
    """
    JobApplicationCrew class to coordinate the job application and resume tailoring workflow.
    Automatically loads configuration YAMLs and collects agent and task methods.
    """

    agents_config: dict = 'config/job_application_agents.yaml' # type: ignore
    tasks_config: dict = 'config/job_application_tasks.yaml' # type: ignore

    agents: list[Agent]
    tasks: list[Task]
    
    def __init__(self, llm=None) -> None:
        """
        Initializes the JobApplicationCrew with standard LLM and tools.
        
        Args:
            llm (Optional[LLM]): The LLM instance to be used by agents. Defaults to local qwen2.5:7b.
        """
        self.search_tool = DuckDuckGoSearchTool()
        self.scrape_tool = ScrapeWebsiteTool()
        self.read_resume = FileReadTool(file_path='inputs/amber_resume.md')
        self.llm = llm or get_default_llm()

    @agent
    def researcher(self) -> Agent:
        return Agent( # type: ignore
            config=self.agents_config['researcher'],
            tools=[self.scrape_tool, self.search_tool],
            verbose=True,
            llm=self.llm
        )

    @agent
    def profiler(self) -> Agent:
        return Agent( # type: ignore
            config=self.agents_config['profiler'],
            tools=[self.scrape_tool, self.search_tool, self.read_resume],
            verbose=True,
            llm=self.llm
        )

    @agent
    def resume_strategist(self) -> Agent:
        return Agent( # type: ignore
            config=self.agents_config['resume_strategist'],
            tools=[self.scrape_tool, self.search_tool, self.read_resume],
            verbose=True,
            llm=self.llm
        )

    @agent
    def interview_preparer(self) -> Agent:
        return Agent( # type: ignore
            config=self.agents_config['interview_preparer'],
            tools=[self.scrape_tool, self.search_tool, self.read_resume],
            verbose=True,
            llm=self.llm
        )

    @task
    def research_task(self) -> Task:
        return Task( # type: ignore
            config=self.tasks_config['research_task'],
            agent=self.researcher(), # type: ignore
            async_execution=True
        )

    @task
    def profile_task(self) -> Task:
        return Task( # type: ignore
            config=self.tasks_config['profile_task'],
            agent=self.profiler(), # type: ignore
            async_execution=True
        )

    @task
    def resume_strategy_task(self) -> Task:
        return Task( # type: ignore
            config=self.tasks_config['resume_strategy_task'],
            agent=self.resume_strategist(), # type: ignore
            context=[self.research_task(), self.profile_task()], # type: ignore
            output_file="outputs/tailored_resume.md"
        )

    @task
    def interview_preparation_task(self) -> Task:
        return Task( # type: ignore
            config=self.tasks_config['interview_preparation_task'],
            agent=self.interview_preparer(), # type: ignore
            context=[self.research_task(), self.profile_task(), self.resume_strategy_task()], # type: ignore
            output_file="outputs/interview_materials.md"
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents, # type: ignore
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
            memory=False
        )
