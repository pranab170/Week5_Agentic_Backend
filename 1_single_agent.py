from fastapi import FastAPI
from pydantic import BaseModel
from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, START, END
from typing import TypedDict

app = FastAPI(title="Single Agent Local API")

class State(TypedDict):
    messages: str
    response: str

llm = ChatOllama(model="llama3.1")

def process_message(state: State):
    res = llm.invoke(state["messages"])
    return {"response": res.content}

graph_builder = StateGraph(State)
graph_builder.add_node("agent", process_message)
graph_builder.add_edge(START, "agent")
graph_builder.add_edge("agent", END)
graph = graph_builder.compile()

class QueryRequest(BaseModel):
    text: str

@app.post("/chat")
def chat_with_agent(query: QueryRequest):
    result = graph.invoke({"messages": query.text})
    return {"answer": result["response"]}