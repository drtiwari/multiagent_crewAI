# Codebase Reference Map

This document outlines the layout, structures, docstrings, and roles of the modules across the `sr_multiagent` project.

---

## 📂 Project Directory Structure

```
sr_multiagent/
├── .agents/
│   └── AGENTS.md                  # Project rules & guidelines
├── docs/
│   ├── codebase_reference.md      # This codebase map
│   ├── functional.md              # Functional overview
│   └── technical.md               # Technical detailed docs
├── inputs/
│   ├── blog.json                  # Input parameters for BlogCrew
│   ├── support.json               # Input parameters for SupportCrew
│   ├── outreach.json              # Input parameters for OutreachCrew
│   ├── event.json                 # Input parameters for EventCrew
│   ├── finance.json               # Input parameters for FinanceCrew
│   └── job_application.json       # Input parameters for JobApplicationCrew
├── outputs/                       # Final markdown results & terminal logs (runtime)
├── src/
│   ├── __init__.py
│   ├── llm.py                     # Centralized LLM configuration
│   ├── logger.py                  # Stream redirection & logging helpers
│   ├── tools.py                   # Centralized custom tools (DDG, Sentiment)
│   └── crews/
│       ├── __init__.py
│       ├── config/
│       │   ├── blog_agents.yaml   # Agent definitions for BlogCrew
│       │   ├── blog_tasks.yaml    # Task definitions for BlogCrew
│       │   ├── event_agents.yaml  # Agent definitions for EventCrew
│       │   ├── event_tasks.yaml   # Task definitions for EventCrew
│       │   ├── finance_agents.yaml# Agent definitions for FinanceCrew
│       │   ├── finance_tasks.yaml # Task definitions for FinanceCrew
│       │   ├── outreach_agents.yaml# Agent definitions for OutreachCrew
│       │   ├── outreach_tasks.yaml # Task definitions for OutreachCrew
│       │   ├── support_agents.yaml# Agent definitions for SupportCrew
│       │   ├── support_tasks.yaml # Task definitions for SupportCrew
│       │   ├── job_application_agents.yaml # Agent definitions for JobApplicationCrew
│       │   └── job_application_tasks.yaml # Task definitions for JobApplicationCrew
│       ├── blog_crew.py           # CrewBase class for content creation
│       ├── event_crew.py          # CrewBase class for event planning
│       ├── finance_crew.py        # CrewBase class for financial analysis
│       ├── outreach_crew.py       # CrewBase class for sales outreach
│       ├── support_crew.py        # CrewBase class for customer supportation
│       └── job_application_crew.py# CrewBase class for job application preparation
├── main.py                        # Unified entry-point runner script
├── requirements.txt               # Project dependencies
└── pyrefly.toml                   # Pyrefly linter configuration
```

---

## 🛠️ Modules & File Reference

### 1. Root Scripts

#### [main.py](../main.py)
* **Description**: The unified runner entry-point for the project. It uses `argparse` to select between running the `blog`, `support`, `outreach`, `event`, `finance`, or `job_application` crews, loads inputs from `inputs/<crew>.json`, and executes the crew while redirecting all console output to the `outputs/` folder.
* **Key Functions**:
  * `load_inputs(file_path)`: Reads and parses input configurations in JSON.
  * `run()`: Entry function that parses CLI args, initializes the centrally configured LLM, instantiates the selected crew, and redirects terminal output via the logger context manager.

---

### 2. Source Code (`src/`)

#### [src/llm.py](../src/llm.py)
* **Description**: Centralizes the LLM configuration for the project.
* **Key Functions**:
  * `get_default_llm()`: Instantiates and returns a `crewai.LLM` object pointing to the local Ollama instance running `qwen2.5:7b` with streaming enabled.

#### [src/logger.py](../src/logger.py)
* **Description**: Handles output capturing, duplication (`Tee`), and logging level overrides.
* **Key Classes & Functions**:
  * `Tee`: Custom class that acts like a shell `tee`, writing stream data both to the screen and to a file while safely ignoring closed-file errors and stripping ANSI escape sequences for log files.
  * `suppress_warnings()`: Configures Python logging to hide verbose root/third-party messages (like missing YAML warnings).
  * `redirect_stdout_to_file(file_path)`: Context manager that captures all stdout and stderr streams and redirects them using `Tee`.

#### [src/tools.py](../src/tools.py)
* **Description**: Centralizes custom tools used by various agents to ensure reusability.
* **Key Classes**:
  * `SentimentAnalysisTool`: Evaluates the sentiment of text (always returning `"positive"`).
  * `DuckDuckGoSearchTool`: Connects to DuckDuckGo search API with built-in scraping and mock-data fallback logic for robust, offline-resilient execution.

---

### 3. Agent Crews (`src/crews/`)

#### [src/crews/blog_crew.py](../src/crews/blog_crew.py)
* **Description**: Defines `BlogCrew` to plan, write, and edit articles.
* **YAML Config Paths**:
  * `agents_config`: `'config/blog_agents.yaml'`
  * `tasks_config`: `'config/blog_tasks.yaml'`
* **Key Decorator Methods**:
  * `planner()`: Defines the Content Planner agent.
  * `writer()`: Defines the Content Writer agent.
  * `editor()`: Defines the Editor agent.
  * `plan()`: Task to draft a detailed article outline.
  * `write()`: Task to write the article draft based on the outline.
  * `edit()`: Task to proofread the draft and output to `outputs/blog_post_{topic}.md`.
  * `crew()`: Creates the `Crew` object to sequentially run these tasks.

#### [src/crews/support_crew.py](../src/crews/support_crew.py)
* **Description**: Defines `SupportCrew` to resolve customer inquiries.
* **YAML Config Paths**:
  * `agents_config`: `'config/support_agents.yaml'`
  * `tasks_config`: `'config/support_tasks.yaml'`
* **Key Decorator Methods**:
  * `support_agent()`: Defines the Senior Support Representative agent.
  * `qa_agent()`: Defines the Support Quality Assurance Specialist agent.
  * `inquiry_resolution()`: Task that leverages `ScrapeWebsiteTool` to resolve the customer inquiry.
  * `quality_assurance()`: Task that reviews the response and saves it to `outputs/support_response_{customer}.md`.
  * `crew()`: Creates the `Crew` object to sequentially run these tasks.

#### [src/crews/outreach_crew.py](../src/crews/outreach_crew.py)
* **Description**: Defines `OutreachCrew` to profile high-value leads and construct personalized outreach campaigns, importing custom tools from `src.tools`.
* **YAML Config Paths**:
  * `agents_config`: `'config/outreach_agents.yaml'`
  * `tasks_config`: `'config/outreach_tasks.yaml'`
* **Key Decorator Methods**:
  * `sales_rep_agent()`: Defines the Sales Representative agent.
  * `lead_sales_rep_agent()`: Defines the Lead Sales Representative agent.
  * `lead_profiling_task()`: Task that utilizes `DirectoryReadTool`, `FileReadTool`, and `DuckDuckGoSearchTool` to profile a lead company.
  * `personalized_outreach_task()`: Task that leverages `SentimentAnalysisTool` and `DuckDuckGoSearchTool` to generate custom email outreach drafts and saves them to `outputs/outreach_campaign_{lead_name}.md`.
  * `crew()`: Creates the `Crew` object to sequentially run these tasks.

#### [src/crews/event_crew.py](../src/crews/event_crew.py)
* **Description**: Defines `EventCrew` to automate event planning workflows including venue selection, logistics, and marketing.
* **YAML Config Paths**:
  * `agents_config`: `'config/event_agents.yaml'`
  * `tasks_config`: `'config/event_tasks.yaml'`
* **Key Decorator Methods**:
  * `venue_coordinator()`: Defines the Venue Coordinator agent.
  * `logistics_manager()`: Defines the Logistics Manager agent.
  * `marketing_communications_agent()`: Defines the Marketing and Communications Agent.
  * `venue_task()`: Task to find and book a venue, outputting to `outputs/venue_details_{event_topic}.json`.
  * `logistics_task()`: Task to coordinate catering and equipment.
  * `marketing_task()`: Task to promote the event, outputting to `outputs/marketing_report_{event_topic}.md`.
  * `crew()`: Creates the `Crew` object to run these tasks.

#### [src/crews/finance_crew.py](../src/crews/finance_crew.py)
* **Description**: Defines `FinanceCrew` to automate financial analysis, trading strategy development, execution planning, and risk assessment.
* **YAML Config Paths**:
  * `agents_config`: `'config/finance_agents.yaml'`
  * `tasks_config`: `'config/finance_tasks.yaml'`
* **Key Decorator Methods**:
  * `data_analyst_agent()`: Defines the Data Analyst agent.
  * `trading_strategy_agent()`: Defines the Trading Strategy Developer agent.
  * `execution_agent()`: Defines the Trade Advisor (Execution) agent.
  * `risk_management_agent()`: Defines the Risk Advisor (Management) agent.
  * `data_analysis_task()`: Task for data analysis.
  * `strategy_development_task()`: Task for strategy development.
  * `execution_planning_task()`: Task for execution planning.
  * `risk_assessment_task()`: Task for risk assessment, outputting to `outputs/finance_report_{stock_selection}.md`.
  * `crew()`: Creates the `Crew` object to hierarchically run these tasks.

#### [src/crews/job_application_crew.py](../src/crews/job_application_crew.py)
* **Description**: Defines `JobApplicationCrew` to automate tailoring a job applicant's resume and interview prep.
* **YAML Config Paths**:
  * `agents_config`: `'config/job_application_agents.yaml'`
  * `tasks_config`: `'config/job_application_tasks.yaml'`
* **Key Decorator Methods**:
  * `researcher()`: Defines the Tech Job Researcher agent.
  * `profiler()`: Defines the Personal Profiler for Engineers agent.
  * `resume_strategist()`: Defines the Resume Strategist for Engineers agent.
  * `interview_preparer()`: Defines the Engineering Interview Preparer agent.
  * `research_task()`: Task to extract job requirements.
  * `profile_task()`: Task to compile a comprehensive profile.
  * `resume_strategy_task()`: Task to tailor the resume, outputting to `outputs/tailored_resume.md`.
  * `interview_preparation_task()`: Task to develop interview materials, outputting to `outputs/interview_materials.md`.
  * `crew()`: Creates the `Crew` object to sequentially run these tasks.

---

### 4. Declarative Configurations (`src/crews/config/`)
* **[blog_agents.yaml](../src/crews/config/blog_agents.yaml)**: Declares roles, goals, and backstories for the content crew.
* **[blog_tasks.yaml](../src/crews/config/blog_tasks.yaml)**: Declares instructions and expected outputs for content tasks.
* **[support_agents.yaml](../src/crews/config/support_agents.yaml)**: Declares support agent roles, goals, and backstories.
* **[support_tasks.yaml](../src/crews/config/support_tasks.yaml)**: Declares support task details.
* **[outreach_agents.yaml](../src/crews/config/outreach_agents.yaml)**: Declares sales representative roles, goals, and backstories.
* **[outreach_tasks.yaml](../src/crews/config/outreach_tasks.yaml)**: Declares lead profiling and outreach task configurations.
* **[event_agents.yaml](../src/crews/config/event_agents.yaml)**: Declares event planning roles, goals, and backstories.
* **[event_tasks.yaml](../src/crews/config/event_tasks.yaml)**: Declares venue selection, logistics, and marketing tasks.
* **[finance_agents.yaml](../src/crews/config/finance_agents.yaml)**: Declares financial analysis agent roles, goals, and backstories.
* **[finance_tasks.yaml](../src/crews/config/finance_tasks.yaml)**: Declares tasks for data analysis, strategy development, execution, and risk assessment.
* **[job_application_agents.yaml](../src/crews/config/job_application_agents.yaml)**: Declares job application agent roles, goals, and backstories.
* **[job_application_tasks.yaml](../src/crews/config/job_application_tasks.yaml)**: Declares job application tasks like researching, profiling, and resume strategy.
