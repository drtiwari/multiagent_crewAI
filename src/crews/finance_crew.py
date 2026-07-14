"""
src/crews/finance_crew.py

This module contains the definition of the FinanceCrew class.
The FinanceCrew is a multi-agent crew that automates financial analysis,
trading strategy development, execution planning, and risk assessment.
"""

from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import ScrapeWebsiteTool
from src.tools import DuckDuckGoSearchTool
from src.llm import get_default_llm

@CrewBase
class FinanceCrew():
    """
    FinanceCrew class to coordinate the financial trading workflow.
    Automatically loads configuration YAMLs and collects agent and task methods.
    """

    agents_config: dict = 'config/finance_agents.yaml' # type: ignore
    tasks_config: dict = 'config/finance_tasks.yaml' # type: ignore

    agents: list[Agent]
    tasks: list[Task]
    
    def __init__(self, llm=None) -> None:
        """
        Initializes the FinanceCrew with the search and scrape tools and standard LLM.
        
        Args:
            llm (Optional[LLM]): The LLM instance to be used by agents. Defaults to local qwen2.5:7b.
        """
        self.search_tool = DuckDuckGoSearchTool()
        self.scrape_tool = ScrapeWebsiteTool()
        self.llm = llm or get_default_llm()

    @agent
    def data_analyst_agent(self) -> Agent:
        """
        Creates the Data Analyst agent.

        Returns:
            Agent: The Data Analyst agent instance.
        """
        return Agent( # type: ignore
            config=self.agents_config['data_analyst_agent'],
            tools=[self.search_tool, self.scrape_tool],
            verbose=True,
            llm=self.llm
        )

    @agent
    def trading_strategy_agent(self) -> Agent:
        """
        Creates the Trading Strategy Developer agent.

        Returns:
            Agent: The Trading Strategy Developer agent instance.
        """
        return Agent( # type: ignore
            config=self.agents_config['trading_strategy_agent'],
            tools=[self.search_tool, self.scrape_tool],
            verbose=True,
            llm=self.llm
        )

    @agent
    def execution_agent(self) -> Agent:
        """
        Creates the Trade Advisor (Execution) agent.

        Returns:
            Agent: The Trade Advisor agent instance.
        """
        return Agent( # type: ignore
            config=self.agents_config['execution_agent'],
            tools=[self.search_tool, self.scrape_tool],
            verbose=True,
            llm=self.llm
        )

    @agent
    def risk_management_agent(self) -> Agent:
        """
        Creates the Risk Advisor (Management) agent.

        Returns:
            Agent: The Risk Advisor agent instance.
        """
        return Agent( # type: ignore
            config=self.agents_config['risk_management_agent'],
            tools=[self.search_tool, self.scrape_tool],
            verbose=True,
            llm=self.llm
        )

    @task
    def data_analysis_task(self) -> Task:
        """
        Creates the data analysis task.

        Returns:
            Task: The data analysis task instance.
        """
        return Task( # type: ignore
            config=self.tasks_config['data_analysis_task'],
            agent=self.data_analyst_agent() # type: ignore
        )

    @task
    def strategy_development_task(self) -> Task:
        """
        Creates the strategy development task.

        Returns:
            Task: The strategy development task instance.
        """
        return Task( # type: ignore
            config=self.tasks_config['strategy_development_task'],
            agent=self.trading_strategy_agent() # type: ignore
        )

    @task
    def execution_planning_task(self) -> Task:
        """
        Creates the execution planning task.

        Returns:
            Task: The execution planning task instance.
        """
        return Task( # type: ignore
            config=self.tasks_config['execution_planning_task'],
            agent=self.execution_agent() # type: ignore
        )

    @task
    def risk_assessment_task(self) -> Task:
        """
        Creates the risk assessment task.

        Returns:
            Task: The risk assessment task instance.
        """
        return Task( # type: ignore
            config=self.tasks_config['risk_assessment_task'],
            agent=self.risk_management_agent(), # type: ignore
            output_file="outputs/finance_report_{stock_selection}.md"
        )

    @crew
    def crew(self) -> Crew:
        """
        Creates the Finance crew with a hierarchical process.

        Returns:
            Crew: The initialized finance crew.
        """
        return Crew(
            agents=self.agents, # type: ignore
            tasks=self.tasks,
            process=Process.hierarchical,
            manager_llm=self.llm,
            verbose=True,
            memory=False
        )
