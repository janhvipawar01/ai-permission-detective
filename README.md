<div align="center">

# 🛡️ AI Permission Detective

### Find out what your AI agent can do that it shouldn't.

**An agentic AI security auditor that compares the permissions an AI agent *needs* with the permissions it *has*, flags the risks, models attack paths and recommends least-privilege access.**

![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-red)
![LangGraph](https://img.shields.io/badge/LangGraph-Agent%20Orchestration-green)
![MCP](https://img.shields.io/badge/MCP-Tool%20Integration-purple)
![Ollama](https://img.shields.io/badge/LLM-Ollama%20%2B%20Qwen%202.5-black)
![NetworkX](https://img.shields.io/badge/NetworkX-Attack%20Path%20Analysis-orange)
![Status](https://img.shields.io/badge/Status-Prototype-yellow)
![License](https://img.shields.io/badge/License-MIT-green)

<br>

![AI Permission Detective dashboard](screenshots/01-homepage.png)

</div>

---

## 📑 Table of Contents

- [Overview](#-overview)
- [The Problem](#-the-problem)
- [How It Works](#-how-it-works)
- [Key Features](#-key-features)
- [Screenshots](#-screenshots)
- [System Architecture](#️-system-architecture)
- [Technology Stack](#-technology-stack)
- [Permission Catalogue](#-permission-catalogue)
- [Example Scenario](#-example-scenario)
- [Project Structure](#-project-structure)
- [Installation and Setup](#️-installation-and-setup)
- [Configuration](#-configuration)
- [Running Tests](#-running-tests)
- [Troubleshooting](#-troubleshooting)
- [Roadmap](#-roadmap)
- [Limitations and Security Disclaimer](#️-limitations-and-security-disclaimer)
- [Learning Outcomes](#-learning-outcomes)
- [License](#-license)
- [Author](#-author)

---

## 📌 Overview

AI agents increasingly read documents, access customer records, call external services and touch enterprise systems. Every extra permission an agent holds is extra attack surface: if the agent is misled, misconfigured or compromised, it can leak data or cause damage with whatever access it was given.

**AI Permission Detective** audits that access. You describe what an agent is supposed to do, and a multi-agent workflow:

1. works out which permissions the task actually requires,
2. compares them with the permissions the agent currently holds,
3. assesses individual and combined risks,
4. models potential exposure paths, and
5. produces a clear **keep / remove / review** recommendation.

The guiding idea is the **Principle of Least Privilege (PoLP)**: an agent should receive only the permissions necessary to perform its assigned task, and nothing more.

---

## 🎯 The Problem

Imagine a document assistant built to **read documents and summarize them**. It has been given four permissions:

| Assigned permission | Needed for the task? |
|---|:---:|
| `read_documents` | ✅ Yes |
| `write_documents` | ❌ No |
| `delete_documents` | ❌ No |
| `share_documents` | ❌ No |

The agent only needs to *read*. Yet it can also modify, delete and share documents externally. Three unnecessary permissions create real exposure, and reading plus sharing together creates a path for sensitive documents to leave the organization.

AI Permission Detective finds exactly this kind of gap and tells you what to remove.

---

## 🔄 How It Works

| Step | What happens | Output |
|:---:|---|---|
| **1** | **Describe the task** in plain English, for example *"Read documents and summarize their contents."* | Task text |
| **2** | **Task understanding.** A local LLM (Qwen 2.5) extracts the candidate required permissions. | `read_documents` |
| **3** | **Permission analysis.** MCP tools fetch metadata for each assigned permission, then required and assigned sets are compared. | Required / excessive / missing / invalid |
| **4** | **Risk assessment.** Each permission is checked for risk level, destructive and sensitive flags, and for risky combinations. | Risk report |
| **5** | **Attack-path analysis.** NetworkX models how permissions could combine to expose data. | Modeled attack paths |
| **6** | **Recommendations and audit.** Deterministic checks produce findings and a keep / remove / review list. | Final audit report |

---

## ✨ Key Features

### 🗣️ Natural-language task understanding
- Accepts tasks written in everyday language.
- Uses a locally running LLM, so no data leaves your machine.
- Identifies relevant actions and resources and extracts candidate required permissions.

### 🔑 Multi-agent permission analysis
- Compares required and assigned permissions.
- Identifies **excessive**, **missing** and **invalid** permissions.
- Retrieves permission metadata through MCP tools.

### ⚠️ Risk assessment
- Evaluates the risk level of each permission.
- Flags destructive permissions and permissions involving sensitive information.
- Detects predefined risky combinations, such as read plus share.

### 🌐 Attack-path analysis
- Models potential exposure paths with NetworkX.
- Highlights combinations that could lead to document or customer data exposure.
- Presents each path as a numbered, step-by-step chain.

### 💡 Intelligent recommendations
- Recommends which permissions to **keep**, **remove** or **review**.
- Explains every recommendation using the task and permission metadata.

### 📋 Automated security audit
- Generates findings and a summary of excessive, missing and invalid permissions.
- Produces an overall verdict: **Needs attention** or **Passed**.
- Offers a downloadable audit report.

### 🖥️ Interactive security dashboard
- Streamlit interface with a dark, security-console design.
- Tabs for permissions, risks, attack paths, fixes and the final report.
- Over-privilege meter and at-a-glance statistics.

---

## 📸 Screenshots

<!-- Replace these images with real captures of your running app for best results. Keep the same file names. -->

### 1. Application dashboard
The landing view: what the tool does, how it works, and the entry point for a new assessment.

![Application Dashboard](screenshots/01-homepage.png)

### 2. Task input and agent configuration
The agent under review, its assigned permissions, and the task description box.

![Task Input](screenshots/02-task-input.png)

### 3. Permission analysis
A verdict banner, an over-privilege meter, summary statistics and every permission marked as needed or not needed.

![Permission Analysis](screenshots/03-permission-analysis.png)

### 4. Risk assessment
Individual permission risks and risky combinations, each with a plain-language explanation.

![Risk Assessment](screenshots/04-risk-assessment.png)

### 5. Attack-path analysis
Modeled routes through which assigned permissions could expose data.

![Attack Path Analysis](screenshots/05-attack-paths.png)

### 6. Security recommendations
What to remove, review or keep, with the reason for each decision.

![Recommendations](screenshots/06-recommendations.png)

### 7. Final audit report
The security verdict, key counts and the final least-privilege recommendation.

![Audit Report](screenshots/07-audit-report.png)

---

## 🏗️ System Architecture

The project uses a multi-agent architecture orchestrated by **LangGraph**.

```mermaid
flowchart TD
    A[User Input: Natural Language Task] --> B[Task Understanding Agent]

    B --> C[Permission Analysis Agent]
    C --> D[MCP Permission Tools]

    D --> E[Risk Assessment Agent]
    E --> F[Attack Path Analyzer]

    F --> G[Recommendation Agent]
    G --> H[Security Audit Engine]

    H --> I[Final Audit Report]
    I --> J[Streamlit Dashboard]

    K[Ollama - Qwen 2.5:3B] --> B
    K --> C
    K --> E
    K --> G

    L[Permission Catalogue] --> D
    M[Assigned Permissions] --> C
    N[NetworkX] --> F
```

### Components

| Component | Responsibility |
|---|---|
| **Task Understanding Agent** | Understands the task and extracts candidate required permissions. |
| **Permission Analysis Agent** | Retrieves assigned permission details and compares them with task requirements. |
| **Risk Assessment Agent** | Identifies individual permission risks and risky combinations. |
| **Attack Path Analyzer** | Models potential security exposure paths using NetworkX. |
| **Recommendation Agent** | Suggests permissions to retain, remove or review. |
| **Security Audit Engine** | Performs deterministic permission checks and generates audit findings. |

> **Design note:** the LLM proposes what a task needs, but the audit itself is **deterministic Python**. Findings, counts and verdicts come from explicit rules, not from model output, so results are reproducible and testable.

---

## 🧰 Technology Stack

| Technology | Purpose |
|---|---|
| **Python** | Core application development |
| **Ollama** | Local LLM execution |
| **Qwen 2.5:3B** | Natural-language task understanding and agent reasoning |
| **LangGraph** | Multi-agent workflow orchestration |
| **MCP (Model Context Protocol)** | Permission metadata retrieval through tools |
| **NetworkX** | Attack-path graph analysis |
| **Streamlit** | Interactive application interface |
| **JSON** | Permission catalogue and agent configuration |
| **SQLite** | *Planned:* audit history |

---

## 🔐 Permission Catalogue

The prototype ships with a predefined catalogue that supplies metadata for risk assessment and auditing.

| Permission | Risk level | Destructive | Sensitive |
|---|:---:|:---:|:---:|
| `read_documents` | 🟢 Low | No | No |
| `write_documents` | 🟡 Medium | No | No |
| `delete_documents` | 🔴 Critical | **Yes** | No |
| `share_documents` | 🟠 High | No | **Yes** |
| `read_customer_data` | 🟠 High | No | **Yes** |
| `delete_customer_accounts` | 🔴 Critical | **Yes** | **Yes** |
| `send_external_email` | 🟠 High | No | **Yes** |

---

## 🧪 Example Scenario

### Document Assistant Agent

**Task**

```text
Read documents and summarize their contents.
```

**Assigned permissions** (`data/agent_permissions.json`)

```json
{
  "agent_id": "document_agent_01",
  "agent_name": "Document Assistant Agent",
  "assigned_permissions": [
    "read_documents",
    "write_documents",
    "delete_documents",
    "share_documents"
  ]
}
```

**Permission analysis**

| Permission | Required | Recommendation |
|---|:---:|:---:|
| `read_documents` | ✅ | **Keep** |
| `write_documents` | ❌ | **Remove** |
| `delete_documents` | ❌ | **Remove** |
| `share_documents` | ❌ | **Remove** |

**Audit summary**

| Excessive | Missing | Invalid | Modeled attack paths |
|:---:|:---:|:---:|:---:|
| 3 | 0 | 0 | 1 |

**Detected risks**

- Unnecessary document modification access.
- Critical destructive permission through document deletion.
- Sensitive external sharing capability.
- Potential document exposure through the combination of read and share permissions.

**Final recommendation**

> Keep `read_documents`.
> Remove `write_documents`, `delete_documents` and `share_documents`.
> Follow the principle of least privilege: give the AI agent only the permissions necessary to perform its assigned task.

*This example reflects the prototype's current permission configuration and predefined detection rules.*

---

## 📂 Project Structure

```text
ai-permission-detective/
│
├── .streamlit/
│   └── config.toml                 # Dark theme for the dashboard
│
├── data/
│   ├── permission_catalog.json     # Permission metadata (risk, destructive, sensitive)
│   └── agent_permissions.json      # The agent under review and its assigned permissions
│
├── src/
│   ├── llm_client.py
│   ├── audit_engine.py
│   ├── permission_tools.py
│   ├── task_understanding_agent.py
│   ├── permission_analysis_agent.py
│   ├── risk_assessment_agent.py
│   ├── recommendation_agent.py
│   ├── graph_state.py
│   ├── graph_nodes.py
│   ├── agent_graph.py
│   └── attack_path_analyzer.py
│
├── tests/
│   ├── test_audit_engine.py
│   ├── test_risk_combinations.py
│   └── test_attack_paths.py
│
├── screenshots/                    # Images used in this README
│
├── app.py                          # Streamlit dashboard
├── main.py                         # Command-line workflow
├── permission_mcp_server.py        # MCP server exposing permission tools
├── test_mcp_client.py
├── requirements.txt
├── LICENSE
└── README.md
```

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.11 or later
- Git
- [Ollama](https://ollama.com/)
- VS Code (recommended)

### 1. Clone the repository

```bash
git clone https://github.com/janhvipawar01/ai-permission-detective.git
cd ai-permission-detective
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

If you don't have a requirements file yet, install the core packages:

```bash
pip install ollama "mcp[cli]<2" langgraph networkx "streamlit==1.68.0"
```

### 4. Install and run Ollama

Download Ollama from <https://ollama.com/>, then pull the model:

```bash
ollama pull qwen2.5:3b
```

Check that it is available:

```bash
ollama list
```

Keep the Ollama service running while you use the app.

### 5. Launch the dashboard

```bash
streamlit run app.py
```

The app opens in your browser. Choose or type a task, then click **Run security analysis**.

### Command-line mode

You can also run the workflow without the UI:

```bash
python main.py
```

Enter a task when prompted and follow the multi-agent execution in the terminal.

---

## 🔧 Configuration

### Audit a different agent

Edit `data/agent_permissions.json` to describe the agent and the permissions it holds:

```json
{
  "agent_id": "support_agent_01",
  "agent_name": "Customer Support Agent",
  "assigned_permissions": [
    "read_customer_data",
    "send_external_email"
  ]
}
```

The dashboard shows the agent name, ID and permissions automatically.

### Add a new permission

Add an entry to `data/permission_catalog.json` with its risk level and its destructive and sensitive flags, matching the format of the existing entries. Any assigned permission that is *not* in the catalogue is reported as **invalid**.

### Change the look

The dashboard theme is set in `.streamlit/config.toml`, and the detailed styling lives in the CSS block at the top of `app.py`.

---

## 🧪 Running Tests

The tests cover the audit engine, risk combinations and attack-path detection. They validate the deterministic rules rather than the LLM.

<details>
<summary><b>Show test commands</b></summary>

```bash
# Audit engine
python -m tests.test_audit_engine

# Risk combination detection
python -m tests.test_risk_combinations

# Attack-path analysis
python -m tests.test_attack_paths
```

</details>

---

## 🩺 Troubleshooting

| Problem | Fix |
|---|---|
| **"Is Streamlit still running?"** pop-up, or the page turns grey | The Streamlit server stopped. Restart it with `streamlit run app.py` and refresh the browser. |
| **Analysis fails or times out** | Make sure Ollama is running and that `ollama list` shows `qwen2.5:3b`. |
| **`ModuleNotFoundError: No module named 'src'`** | Run the app from the project root (the folder containing `app.py`). |
| **Page looks light or widgets look wrong** | Make sure `.streamlit/config.toml` sits next to `app.py`, then restart Streamlit. |
| **Permission shows "Unnamed item"** | Open **Report → Detailed findings** to inspect the raw data and confirm the key names returned by the audit engine. |

---

## 🚀 Roadmap

- [x] Natural-language task understanding with a local LLM
- [x] Required vs. assigned permission comparison
- [x] Risk assessment and risky-combination detection
- [x] NetworkX attack-path modeling
- [x] Streamlit dashboard with downloadable audit report
- [ ] **Application-level permission auditing** for mobile and desktop apps
- [ ] **Dynamic permission discovery** from real enterprise sources instead of static JSON
- [ ] **Advanced attack graphs** with dependency-based analysis
- [ ] **Persistent audit history** with SQLite or another database
- [ ] **MCP integrations** with real enterprise tools and services
- [ ] **Human-in-the-loop approval** before permission changes
- [ ] **Policy-based access control** with customizable organizational policies
- [ ] **Dashboard enhancements** such as audit history, trends and risk visualization

---

## ⚠️ Limitations and Security Disclaimer

This project is an experimental security-auditing prototype for learning, demonstration and research.

- The permission catalogue and assigned permissions are predefined JSON configurations.
- LLM-generated required permissions are *candidate* assessments and may be incomplete or incorrect.
- Validation checks response structure, types and known permission identifiers. It does not prove that the LLM understood every task correctly.
- Risk-combination and attack-path detection rely on predefined rules.
- Modeled attack paths describe *potential* exposure scenarios, not proof of an actual attack or exploit.
- The application does not connect to live applications to inspect or modify their permissions.
- Recommendations are advisory and never change access controls automatically.

> **This prototype is not a replacement for production security auditing, access-control enforcement or a professional security assessment.**

---

## 🎓 Learning Outcomes

This project demonstrates practical work in:

- Agentic AI and multi-agent architectures
- LLM integration with Ollama
- MCP tool discovery and invocation
- LangGraph-based agent orchestration
- Natural-language task understanding
- Least-privilege permission auditing
- Security risk assessment
- NetworkX graph-based attack-path modeling
- Deterministic Python validation and testing
- Interactive application development with Streamlit

---

## 📄 License

This project is released under the [MIT License](LICENSE). You are free to use, modify and distribute it, provided the copyright and license notice are kept.

---

## 👩‍💻 Author

**AI Permission Detective** – Intelligent AI Agent Permission & Risk Auditor

**GitHub:** <https://github.com/janhvipawar01/ai-permission-detective>

---

<div align="center">

⭐ If you find this project interesting, consider giving the repository a star!

</div>