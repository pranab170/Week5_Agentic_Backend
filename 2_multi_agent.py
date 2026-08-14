from fastapi import FastAPI
from pydantic import BaseModel
from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, START, END
from typing import TypedDict

app = FastAPI(title="Multi-Agent Local API")

class State(TypedDict):
    query: str
    research_data: str
    final_answer: str

llm = ChatOllama(model="llama3.1")

def researcher_node(state: State):
    prompt = f"Research this topic and provide 3 key factual bullet points: {state['query']}"
    res = llm.invoke(prompt)
    return {"research_data": res.content}

def writer_node(state: State):
    prompt = f"Format this raw research into a professional, easy-to-read summary:\n{state['research_data']}"
    res = llm.invoke(prompt)
    return {"final_answer": res.content}

graph_builder = StateGraph(State)
graph_builder.add_node("researcher", researcher_node)
graph_builder.add_node("writer", writer_node)

graph_builder.add_edge(START, "researcher")
graph_builder.add_edge("researcher", "writer")
graph_builder.add_edge("writer", END)
graph = graph_builder.compile()

class QueryRequest(BaseModel):
    text: str

@app.post("/chat")
def chat_with_agents(query: QueryRequest):
    result = graph.invoke({"query": query.text})
    return {"answer": result["final_answer"]}