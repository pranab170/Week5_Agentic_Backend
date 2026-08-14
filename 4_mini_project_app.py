from fastapi import FastAPI
from pydantic import BaseModel
from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages
from langchain_core.tools import tool
from langgraph.prebuilt import ToolNode, tools_condition

# 1. Initialize FastAPI Server for the Mini Project Platform
app = FastAPI(
    title="AI Workflow Automation Platform",
    description="Mini Project: Multi-Agent Workflow, Task Automation & Local LLM Backend"
)

# 2. Define Local System Tools for Workflow Automation
@tool
def read_local_tasks() -> str:
    """Use this tool to read current pending tasks from the local system workspace."""
    try:
        file_path = r"C:\Users\Pranab\Desktop\Week5_Agentic_Backend\tasks.txt"
        with open(file_path, "r") as file:
            return file.read()
    except FileNotFoundError:
        return "Workspace task file not found."

@tool
def add_new_task(new_task: str) -> str:
    """Use this tool to automate and add a new verified task to the workspace."""
    try:
        file_path = r"C:\Users\Pranab\Desktop\Week5_Agentic_Backend\tasks.txt"
        with open(file_path, "a") as file:
            file.write(f"\n- {new_task}")
        return f"Successfully automated and added task: {new_task}"
    except Exception as e:
        return f"Error updating workspace: {str(e)}"

tools = [read_local_tasks, add_new_task]

# 3. Define State Management for LangGraph
class State(TypedDict):
    messages: Annotated[list, add_messages]

# 4. Connect to Local Llama 3.1 Model via Ollama and Bind Tools
llm = ChatOllama(model="llama3.1")
llm_with_tools = llm.bind_tools(tools)

# 5. Define Workflow Nodes
def workflow_agent_node(state: State):
    """Main Orchestrator Agent that decides whether to execute local tools or answer."""
    response = llm_with_tools.invoke(state["messages"])
    return {"messages": [response]}

tool_node = ToolNode(tools=tools)

# 6. Build the Advanced LangGraph Workflow Platform
graph_builder = StateGraph(State)
graph_builder.add_node("workflow_agent", workflow_agent_node)
graph_builder.add_node("tools", tool_node)

# Routing Logic
graph_builder.add_edge(START, "workflow_agent")
graph_builder.add_conditional_edges("workflow_agent", tools_condition)
graph_builder.add_edge("tools", "workflow_agent")
graph = graph_builder.compile()

# 7. Define API Request Schema
class WorkflowRequest(BaseModel):
    text: str

# 8. Create the Main Platform API Endpoint
@app.post("/workflow/run")
def run_ai_workflow(request: WorkflowRequest):
    """Triggers the local multi-agent workflow automation pipeline."""
    result = graph.invoke({"messages": [("user", request.text)]})
    return {"platform_output": result["messages"][-1].content}