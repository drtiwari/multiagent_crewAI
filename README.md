# 🚀 SrMultiagent Framework

A powerful, highly modular multi-agent automation framework built on **CrewAI** and powered by local LLMs (e.g., `qwen3` via Ollama). 

This project orchestrates various specialized "crews" of AI agents to autonomously handle complex workflows like content generation, financial analysis, event planning, customer support, sales outreach, and job application preparation.

---

## 🌟 Available Crews

The framework features 6 independent crews. Each crew has specialized agents, tasks, and tools configured declaratively in YAML:

1. **✍️ Blog Content Crew** (`blog`): Plans, writes, and edits high-quality, SEO-optimized blog posts based on a single topic.
2. **🤝 Customer Support Crew** (`support`): Empathically resolves technical customer inquiries by scraping documentation and ensuring quality assurance.
3. **🚀 Sales Outreach Crew** (`outreach`): Profiles high-value corporate leads and generates personalized, high-conversion email outreach campaigns.
4. **🎉 Event Planning Crew** (`event`): Automates event workflows, including venue selection, catering logistics, and targeted marketing campaigns.
5. **📈 Financial Analysis Crew** (`finance`): Uses hierarchical management to monitor market data, develop trading strategies, plan executions, and assess risks.
6. **💼 Job Application Crew** (`job_application`): Tailors resumes and generates custom interview prep materials specifically aligned with a provided job posting.

---

## ⚙️ How It Works

1. **Unified Entry Point**: Everything runs through [`main.py`](./main.py). You simply pass the name of the crew you want to run.
2. **JSON Inputs**: Each crew reads its parameters from a specific JSON file in the `inputs/` directory (e.g., `inputs/blog.json`).
3. **Outputs & Auditing**: All generated markdown reports, JSON data, and full terminal execution logs (for auditing LLM thoughts and tool uses) are automatically saved to the `outputs/` directory.

---

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.11+
- Ollama running locally on port `11434` with your preferred model (default is `qwen3:4b-thinking-2507-q4_K_M`).

### 2. Environment Setup
```powershell
# Activate your virtual environment (Windows)
.venv\Scripts\activate

# Install dependencies (if not already installed)
pip install -r requirements.txt
```

### 3. Run a Crew
Execute the main script and pass the name of the crew:
```powershell
# Set UTF-8 to prevent emoji encoding errors in the Windows terminal
$env:PYTHONUTF8=1

# Example: Run the Finance Crew
python main.py finance

# Example: Run the Job Application Crew
python main.py job_application
```

*Valid crew arguments:* `blog`, `support`, `outreach`, `event`, `finance`, `job_application`.

---

## 📚 Documentation

For deeper dives into the architecture and workflows, check out the `docs/` folder:
- 🗺️ **[Codebase Reference Map](docs/codebase_reference.md)**: A complete map of the project layout, modules, and file roles.
- 🎯 **[Functional Documentation](docs/functional.md)**: Detailed breakdown of each crew's sequential/hierarchical workflows, agent responsibilities, and expected deliverables.
- 🏗️ **[Technical Documentation](docs/technical.md)**: Details on the runtime environment, centralized LLM configuration, custom tools, and type-checking (Mypy) guidelines.

---

## 🛠️ Troubleshooting

- **`can't open file '...main.py': No such file or directory`**: Ensure you are running the command from the root directory of the project.
- **`ModuleNotFoundError: No module named 'crewai'`**: You are using the global Python interpreter. Make sure your `.venv` is activated or use `.venv\Scripts\python main.py`.
