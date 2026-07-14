"""
src/crews/blog_crew.py

This module contains the definition of the BlogCrew class.
The BlogCrew is a multi-agent crew that plans, writes, and edits blog posts
sequentially using local LLM configuration and declarative configuration files.
"""

from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from src.llm import get_default_llm

@CrewBase
class BlogCrew():
    """
    BlogCrew class to coordinate the blog content creation workflow.
    Automatically loads configuration YAMLs and collects agent and task methods.
    """

    agents_config: dict = 'config/blog_agents.yaml' # type: ignore
    tasks_config: dict = 'config/blog_tasks.yaml' # type: ignore

    agents: list[Agent]
    tasks: list[Task]
    
    def __init__(self, llm=None) -> None:
        """
        Initializes the BlogCrew with a central LLM instance.

        Args:
            llm (Optional[LLM]): The LLM instance to be used by agents. Defaults to local qwen2.5:7b.
        """
        self.llm = llm or get_default_llm()

    @agent
    def planner(self) -> Agent:
        """
        Creates the Content Planner agent.

        Returns:
            Agent: The Content Planner agent instance.
        """
        return Agent( # type: ignore
            config=self.agents_config['planner'],
            allow_delegation=False,
            verbose=True,
            llm=self.llm
        )

    @agent
    def writer(self) -> Agent:
        """
        Creates the Content Writer agent.

        Returns:
            Agent: The Content Writer agent instance.
        """
        return Agent( # type: ignore
            config=self.agents_config['writer'],
            allow_delegation=False,
            verbose=True,
            llm=self.llm
        )

    @agent
    def editor(self) -> Agent:
        """
        Creates the Editor agent.

        Returns:
            Agent: The Editor agent instance.
        """
        return Agent( # type: ignore
            config=self.agents_config['editor'],
            allow_delegation=False,
            verbose=True,
            llm=self.llm
        )

    @task
    def plan(self) -> Task:
        """
        Creates the blog post planning task.

        Returns:
            Task: The planning task instance.
        """
        return Task( # type: ignore
            config=self.tasks_config['plan'],
            agent=self.planner() # type: ignore
        )

    @task
    def write(self) -> Task:
        """
        Creates the blog post writing task.

        Returns:
            Task: The writing task instance.
        """
        return Task( # type: ignore
            config=self.tasks_config['write'],
            agent=self.writer() # type: ignore
        )

    @task
    def edit(self) -> Task:
        """
        Creates the blog post editing task.

        Returns:
            Task: The editing task instance.
        """
        return Task( # type: ignore
            config=self.tasks_config['edit'],
            agent=self.editor(), # type: ignore
            output_file="outputs/blog_post_{topic}.md"
        )

    @crew
    def crew(self) -> Crew:
        """
        Creates and returns the Blog Crew object.

        Returns:
            Crew: The Crew object configured to run sequential processing.
        """
        return Crew(
            agents=self.agents,  # type: ignore # Automatically collected by @CrewBase
            tasks=self.tasks,    # Automatically collected by @CrewBase
            process=Process.sequential,
            verbose=True
        )
