# Technical Documentation

This document describes the technical architecture, runtime environment, type safety guidelines, and deployment specifications for the `sr_multiagent` project.

---

## 🏗️ Technical Architecture

The codebase follows a modular design pattern that separates task/agent declarations, system inputs, custom tools, execution logic, and outputs.

### 1. The Unified Entry-Point (`main.py`)
Rather than maintaining multiple runner scripts, the project uses a single entry-point [main.py](../main.py) that parses CLI parameters to select the crew:
* **Usage**: `python main.py {blog,support,outreach,event,finance,job_application}`
* **Inputs**: Dynamically loads JSON parameters from the `inputs/` folder based on the arguments.
* **Logging Integration**: Wraps the entire execution in a context manager to redirect terminal stdout and stderr to the `outputs/` folder.

### 2. Centralized Configuration & Tools
* **LLM Setup ([llm.py](../src/llm.py))**: Configures the LLM centrally, using local Ollama (`qwen2.5:7b` at `http://localhost:11434`). This allows swapping models easily without modifying individual crew files.
* **Output capturing ([logger.py](../src/logger.py))**: Handles output stream mirroring using a `Tee` capture that outputs to both standard terminal streams and evaluation logs. It gracefully handles asynchronous crew completed callbacks to prevent closed-file errors and automatically strips ANSI escape sequences for log files.
* **Custom Tools ([tools.py](../src/tools.py))**: Centralizes all custom-written agent tools (e.g. `SentimentAnalysisTool`, `DuckDuckGoSearchTool`), promoting reuse across different crews.

### 3. Declarative Crew Configurations (`src/crews/config/`)
By utilizing CrewAI's `agents_config` and `tasks_config` parameters, we decouple configuration from Python code:
* **YAML Files**: Backstories, goals, task descriptions, and expected outputs are configured in YAML.
* **Code Implementation**: Python code in [blog_crew.py](../src/crews/blog_crew.py), [support_crew.py](../src/crews/support_crew.py), [outreach_crew.py](../src/crews/outreach_crew.py), [event_crew.py](../src/crews/event_crew.py), [finance_crew.py](../src/crews/finance_crew.py), and [job_application_crew.py](../src/crews/job_application_crew.py) only sets up the runtime parameters (such as `llm`, `verbose`, `tools`, and `output_file`).

---

## 💻 Environment & Execution

### 1. Requirements
* **Python version**: `3.11`
* **Core Libraries**:
  * `crewai[litellm]` (Agent Orchestration)
  * `crewai_tools` (Web Scraper and File/Directory tools)
  * `ddgs` (Web search tool helper library)
  * `mypy` (Static type checker)

### 2. Local LLM Setup
Both crews require **Ollama** running locally on port `11434`.
* Ensure Ollama is running.
* Pull the Qwen model: `ollama pull qwen2.5:7b`

### 3. Execution Commands
To run the crews on Windows:
```powershell
# Set UTF-8 encoding environment variable (prevents charmap encoding errors for CrewAI terminal emojis)
$env:PYTHONUTF8=1

# 1. Execute Blog Crew
.venv\Scripts\python main.py blog

# 2. Execute Support Crew
.venv\Scripts\python main.py support

# 3. Execute Outreach Crew
.venv\Scripts\python main.py outreach

# 4. Execute Event Crew
.venv\Scripts\python main.py event

# 5. Execute Finance Crew
.venv\Scripts\python main.py finance

# 6. Execute Job Application Crew
.venv\Scripts\python main.py job_application
```

---

## 🛡️ Static Typing & Linting (Mypy)

The project integrates static type checking through `mypy`.

### 1. Checking Code Types
To run type checking across the project:
```powershell
.venv\Scripts\mypy.exe main.py src/
```

### 2. Typing Best Practices & Workarounds
Because CrewAI dynamically overrides class properties at runtime (e.g. converting config path strings into parsed dictionaries), we use the following workarounds to satisfy standard python static analysis:
* **YAML Config indexing**:
  ```python
  agents_config: dict = 'config/blog_agents.yaml' # type: ignore
  ```
  Type annotating as `dict` permits indexing with string keys (e.g. `self.agents_config['planner']`) without triggering type checker index errors.
* **Type Ignores for Decorators**:
  Mypy gets confused by the class decorators `@agent` and `@task`. We append `# type: ignore` to these instantiation calls to silence false positives in the static checker while maintaining type-safety checks throughout the rest of the application.
