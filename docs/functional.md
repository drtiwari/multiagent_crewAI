# Functional Documentation

This document describes the functional characteristics, multi-agent workflows, and output deliverables of the `sr_multiagent` application.

---

## 🎯 Functional Overview

The `sr_multiagent` application contains multiple independent, specialized multi-agent crews. All crews leverage local LLM intelligence (`qwen2.5:7b`) to perform complex sequences of work (sequential or hierarchical processing), ensuring that results are researched, drafted, and quality-assured before final publication.

---

## 📝 Crew 1: Blog Content Creation

* **Objective**: Plan, write, and edit high-quality blog posts on any input topic.
* **Input Config**: Read from `inputs/blog.json` (e.g. `{ "topic": "Consequences of Social Inequality in Italy 2026" }`).
* **Sequential Workflow**:
  ```
  [Start] ──> Content Planner ──> Content Writer ──> Editor ──> [Outputs]
  ```

### Agents & Roles

1. **Content Planner**
   * *Role*: Researches and outlines the topic.
   * *Responsibilities*: Prioritizes latest trends, identifies key players, defines the target audience, suggests SEO keywords, and structures a comprehensive outline (introduction, key points, CTA).
2. **Content Writer**
   * *Role*: Drafts the article.
   * *Responsibilities*: Expands the Planner's outline into an engaging, opinion-focused article. Naturally integrates SEO keywords and structures the draft into well-defined sections (each with 2 to 3 paragraphs).
3. **Editor**
   * *Role*: Polish and proofread.
   * *Responsibilities*: Reviews the Writer's draft to ensure it aligns with organization voice, checks grammar, verifies journalistic best practices, and creates the final publication draft.

### Deliverables
* **Markdown Post**: Saved to `outputs/blog_post_{topic}.md`.
* **Execution Log**: Saved to `outputs/blog_terminal_{topic}.txt`.

---

## 🤝 Crew 2: Customer Support

* **Objective**: Empathically resolve complex technical support questions and verify answer accuracy.
* **Input Config**: Read from `inputs/support.json` (defines `customer`, `person`, and `inquiry` details).
* **Sequential Workflow**:
  ```
  [Start] ──> Senior Support Representative ──> QA Specialist ──> [Outputs]
  ```

### Agents & Roles

1. **Senior Support Representative**
   * *Role*: Resolves customer technical inquiries.
   * *Responsibilities*: Analyzes the technical inquiry. Leverages the `ScrapeWebsiteTool` to search and scrape the official CrewAI documentation (`https://docs.crewai.com`), ensuring the response matches current best practices, and drafts a friendly, complete reply.
2. **Support Quality Assurance Specialist**
   * *Role*: Quality checking.
   * *Responsibilities*: Reviews the Representative's drafted reply, checking for typos, verification against documentation, friendliness, correctness, and customer satisfaction alignment.

### Deliverables
* **Final Response**: Saved to `outputs/support_response_{customer}.md`.
* **Execution Log**: Saved to `outputs/support_terminal_{customer}.txt`.

---

## 🚀 Crew 3: Customer Outreach Campaign

* **Objective**: Profile potential corporate leads and generate highly personalized outreach emails.
* **Input Config**: Read from `inputs/outreach.json` (defines `lead_name`, `industry`, `key_decision_maker`, `position`, and `milestone`).
* **Sequential Workflow**:
  ```
  [Start] ──> Sales Representative ──> Lead Sales Representative ──> [Outputs]
  ```

### Agents & Roles

1. **Sales Representative**
   * *Role*: Identifies high-value leads and profiles target organizations.
   * *Responsibilities*: Researches target company milestones, personnel, and potential needs using `DirectoryReadTool`, `FileReadTool`, and `DuckDuckGoSearchTool`. Suggests personalized engagement strategies.
2. **Lead Sales Representative**
   * *Role*: Nurtures profiled leads via custom communications.
   * *Responsibilities*: Crafts personalized email campaigns addressing recent milestones. Integrates custom `SentimentAnalysisTool` and `DuckDuckGoSearchTool` to ensure emails are positive, culturally aligned, and professional.

### Deliverables
* **Campaign Drafts**: Saved to `outputs/outreach_campaign_{lead_name}.md`.
* **Execution Log**: Saved to `outputs/outreach_terminal_{lead_name}.txt`.

---

## 💼 Crew 4: Job Application Crew

* **Objective**: Automate tailoring a job applicant's resume and interview prep based on a job description.
* **Input Config**: Read from `inputs/job_application.json` (defines `job_posting_url`, `github_url`, and `personal_writeup`).
* **Sequential Workflow**:
  ```
  [Start] ──> Researcher ──> Profiler ──> Resume Strategist ──> Interview Preparer ──> [Outputs]
  ```

### Agents & Roles

1. **Tech Job Researcher**
   * *Role*: Analyzes the job posting to extract key requirements.
   * *Responsibilities*: Uses web scraping and search tools to identify the qualifications and skills sought by the employer.
2. **Personal Profiler for Engineers**
   * *Role*: Compiles a comprehensive personal and professional profile.
   * *Responsibilities*: Uses provided URLs, write-ups, and resume search tools to synthesize a comprehensive candidate profile.
3. **Resume Strategist for Engineers**
   * *Role*: Tailors the applicant's resume.
   * *Responsibilities*: Aligns the candidate's skills and experiences with the job requirements.
4. **Engineering Interview Preparer**
   * *Role*: Prepares the candidate for the interview.
   * *Responsibilities*: Creates interview questions and talking points to help the candidate stand out.

### Deliverables
* **Tailored Resume**: Saved to `outputs/tailored_resume.md`.
* **Interview Materials**: Saved to `outputs/interview_materials.md`.
* **Execution Log**: Saved to `outputs/job_application_terminal.txt`.

---

## 🎉 Crew 5: Event Planning Crew

* **Objective**: Automate event planning workflows including venue selection, logistics, and marketing.
* **Input Config**: Read from `inputs/event.json` (defines `event_topic`).
* **Sequential Workflow**:
  ```
  [Start] ──> Venue Coordinator ──> Logistics Manager ──> Marketing Agent ──> [Outputs]
  ```

### Agents & Roles

1. **Venue Coordinator**
   * *Role*: Finds and books a venue.
   * *Responsibilities*: Researches potential venues based on event requirements.
2. **Logistics Manager**
   * *Role*: Coordinates logistics.
   * *Responsibilities*: Manages catering, equipment, and event flow.
3. **Marketing and Communications Agent**
   * *Role*: Promotes the event.
   * *Responsibilities*: Develops marketing campaigns to drive attendance.

### Deliverables
* **Venue Details**: Saved to `outputs/venue_details_{event_topic}.json`.
* **Marketing Report**: Saved to `outputs/marketing_report_{event_topic}.md`.
* **Execution Log**: Saved to `outputs/event_terminal_{event_topic}.txt`.

---

## 📈 Crew 6: Financial Analysis Crew

* **Objective**: Automate financial analysis, trading strategy development, execution planning, and risk assessment.
* **Input Config**: Read from `inputs/finance.json` (defines `stock_selection` and `initial_capital`).
* **Hierarchical Workflow**:
  ```
  [Start] ──> Manager ──> [Data Analyst, Trading Strategy, Execution, Risk Management] ──> [Outputs]
  ```

### Agents & Roles

1. **Data Analyst Agent**
   * *Role*: Monitors and analyzes market data.
   * *Responsibilities*: Identifies trends and predicts market movements using statistical modeling and machine learning.
2. **Trading Strategy Developer**
   * *Role*: Develops and tests trading strategies.
   * *Responsibilities*: Formulates strategies using quantitative models and verifies their effectiveness.
3. **Trade Advisor (Execution)**
   * *Role*: Plans trade execution.
   * *Responsibilities*: Suggests optimal trade execution strategies considering price, timing, and market conditions.
4. **Risk Advisor (Management)**
   * *Role*: Evaluates and manages risks.
   * *Responsibilities*: Assesses trading risks and ensures exposure remains within acceptable limits.

### Deliverables
* **Finance Report**: Saved to `outputs/finance_report_{stock_selection}.md`.
* **Execution Log**: Saved to `outputs/finance_terminal_{stock_selection}.txt`.

---

## 📊 Evaluation & Audit Logs

For evaluation and auditing purposes, the application automatically redirects all execution logs:
* Every thought process, tool execution details, and intermediate agent discussions are recorded in real-time.
* You can look under the `outputs/` folder to read the full terminal prints for each run, making it easy to audit agent decisions or track LLM performance.
