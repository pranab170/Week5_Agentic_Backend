from fastapi import FastAPI
from pydantic import BaseModel
from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
from langgraph.graph.message import add_messages
from langchain_core.tools import tool
from langgraph.prebuilt import ToolNode, tools_condition

app = FastAPI(title="Tool-Enabled AI Agent")

@tool
def read_local_tasks() -> str:
    """Use this tool to read the user's pending daily tasks from the local system."""
    try:
        file_path = r"C:\Users\Pranab\Desktop\Week5_Agentic_Backend\tasks.txt"
        with open(file_path, "r") as file:
            return file.read()
    except FileNotFoundError:
        return "Task file not found."

@tool
def add_new_task(new_task: str) -> str:
    """Use this tool to add a new task to the user's daily task list."""
    try:
        file_path = r"C:\Users\Pranab\Desktop\Week5_Agentic_Backend\tasks.txt"
        with open(file_path, "a") as file:
            file.write(f"\n- {new_task}")
        return f"Successfully added: {new_task}"
    except Exception as e:
        return f"Error adding task: {str(e)}"

tools = [read_local_tasks, add_new_task]

class State(TypedDict):
    messages: Annotated[list, add_messages]

llm = ChatOllama(model="llama3.1")
llm_with_tools = llm.bind_tools(tools)

def chatbot_node(state: State):
    response = llm_with_tools.invoke(state["messages"])
    return {"messages": [response]}

tool_node = ToolNode(tools=tools)

graph_builder = StateGraph(State)
graph_builder.add_node("chatbot", chatbot_node)
graph_builder.add_node("tools", tool_node)

graph_builder.add_edge(START, "chatbot")
graph_builder.add_conditional_edges("chatbot", tools_condition)
graph_builder.add_edge("tools", "chatbot")
graph = graph_builder.compile()

class QueryRequest(BaseModel):
    text: str

@app.post("/chat")
def chat_with_agent(query: QueryRequest):
    result = graph.invoke({"messages": [("user", query.text)]})
    return {"answer": result["messages"][-1].content}