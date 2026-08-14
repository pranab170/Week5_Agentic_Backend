<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:1a1b27,100:414868&height=200&section=header&text=Week5%20Agentic%20Backend&fontSize=42&fontColor=7dcfff&animation=fadeIn&fontAlignY=35&desc=Single%20Agent%20%E2%86%92%20Multi-Agent%20%E2%86%92%20Tool-Calling%20Agent%20%E2%86%92%20Workflow%20Platform&descAlignY=55&descAlign=50" width="100%" />

<img src="https://readme-typing-svg.herokuapp.com?font=Fira+Code&weight=600&size=22&pause=1000&color=7DCFFF&center=true&vCenter=true&width=800&lines=Agentic+AI+Backends+with+LangGraph+%26+FastAPI;Local+LLM+Inference+via+Ollama+%2B+Llama+3.1;From+Single-Node+Agents+to+Tool-Using+Workflows" alt="Typing SVG" />

<br>

<a href="https://github.com/pranab170/Week5_Agentic_Backend"><img src="https://img.shields.io/badge/Repo-0d1117?style=for-the-badge&logo=github&logoColor=58a6ff" /></a>
<a href="https://github.com/pranab170"><img src="https://img.shields.io/badge/Author-Pranab-0d1117?style=for-the-badge&logo=github&logoColor=58a6ff" /></a>
<a href="https://pranab-portfolios.pages.dev/"><img src="https://img.shields.io/badge/Portfolio-0d1117?style=for-the-badge&logo=vercel&logoColor=58a6ff" /></a>

</div>

<br>

<img width="100%" src="https://capsule-render.vercel.app/api?type=rect&color=0:1a1b27,100:414868&height=3" />

## 🧠 About This Repo

A week-long, progressive build-up of **agentic AI backends** — each script levels up in complexity, going from a bare single-node agent to a full tool-calling workflow automation platform, all served through **FastAPI** and orchestrated with **LangGraph**, running entirely on a **local LLM** via **Ollama**.

- 🔹 **Local-first** — no external LLM API calls, runs on Llama 3.1 via Ollama
- 🔹 **Graph-based agents** — built with LangGraph `StateGraph`, not linear scripts
- 🔹 **Tool-calling** — later agents can read/write local files as real actions
- 🔹 **API-first** — every agent is exposed as a FastAPI endpoint, ready to be called from any frontend

<br>

<img width="100%" src="https://capsule-render.vercel.app/api?type=rect&color=0:1a1b27,100:414868&height=3" />

## 🛠️ Tech Stack

<div align="center">

![FastAPI](https://img.shields.io/badge/FastAPI-0d1117?style=for-the-badge&logo=fastapi&logoColor=58a6ff)
![LangChain](https://img.shields.io/badge/LangChain-0d1117?style=for-the-badge&logo=chainlink&logoColor=58a6ff)
![LangGraph](https://img.shields.io/badge/LangGraph-0d1117?style=for-the-badge&logoColor=58a6ff)
![Ollama](https://img.shields.io/badge/Ollama-0d1117?style=for-the-badge&logoColor=58a6ff)
![Llama3.1](https://img.shields.io/badge/Llama%203.1-0d1117?style=for-the-badge&logo=meta&logoColor=58a6ff)
![Pydantic](https://img.shields.io/badge/Pydantic-0d1117?style=for-the-badge&logo=pydantic&logoColor=58a6ff)
![Python](https://img.shields.io/badge/Python-0d1117?style=for-the-badge&logo=python&logoColor=58a6ff)

</div>

<br>

<img width="100%" src="https://capsule-render.vercel.app/api?type=rect&color=0:1a1b27,100:414868&height=3" />

## 📂 Project Structure

<table>
<tr>
<td width="50%">

### 1️⃣ `1_single_agent.py`
Minimal single-node LangGraph agent. One node, one LLM call, exposed via `/chat`.

`FastAPI` `LangGraph` `ChatOllama`

</td>
<td width="50%">

### 2️⃣ `2_multi_agent.py`
Two-node pipeline — **Researcher → Writer**. Researches key facts, then formats them into a polished summary. Exposed via `/chat`.

`LangGraph StateGraph` `Sequential Nodes`

</td>
</tr>
<tr>
<td width="50%">

### 3️⃣ `3_tool_agent.py`
Tool-calling agent with `read_local_tasks` and `add_new_task` tools, routed through LangGraph's `ToolNode` + `tools_condition`.

`ToolNode` `Conditional Edges`

</td>
<td width="50%">

### 4️⃣ `4_mini_project_app.py`
Capstone — an "AI Workflow Automation Platform" wrapping the tool-calling agent into a structured app with a `/workflow/run` endpoint.

`Orchestrator Agent` `Workflow API`

</td>
</tr>
</table>

📄 `tasks.txt` — local task list read/updated by the tool-enabled agents.

<br>

<img width="100%" src="https://capsule-render.vercel.app/api?type=rect&color=0:1a1b27,100:414868&height=3" />

## ⚙️ Getting Started

**Prerequisites**
- Python 3.10+
- [Ollama](https://ollama.com/) installed and running locally

```bash
ollama pull llama3.1
```

**Install**

```bash
git clone https://github.com/pranab170/Week5_Agentic_Backend.git
cd Week5_Agentic_Backend
pip install fastapi uvicorn pydantic langchain-ollama langgraph langchain-core
```

**Run any agent**

```bash
uvicorn 1_single_agent:app --reload
```

**Call it**

```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"text": "Explain agentic AI in one line"}'
```

> `4_mini_project_app.py` uses `/workflow/run` instead of `/chat`.

<br>

<img width="100%" src="https://capsule-render.vercel.app/api?type=rect&color=0:1a1b27,100:414868&height=3" />

## ⚠️ Notes

- `3_tool_agent.py` and `4_mini_project_app.py` reference a **hardcoded local path** (`C:\Users\Pranab\Desktop\Week5_Agentic_Backend\tasks.txt`) — update it to your own environment before running these two.
- Built as a hands-on Week 5 exercise in agentic AI — each file builds directly on the concepts of the one before it.

<br>

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:414868,100:1a1b27&height=120&section=footer" width="100%" />

**Pranab** · [GitHub](https://github.com/pranab170) · [Portfolio](https://pranab-portfolios.pages.dev/)

</div>
