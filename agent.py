from datetime import date
from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage
from langgraph.graph import StateGraph, MessagesState, START
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import InMemorySaver
from tools import TOOLS

llm = init_chat_model("google_genai:gemini-3.5-flash-lite").bind_tools(TOOLS)

def call_model(state: MessagesState):
    system = SystemMessage(content=(
        f"You are an expense tracker. Today is {date.today():%A, %Y-%m-%d}. "
        "A week starts on Monday. Use the tools for all saving and totals. "
        "If the amount is missing, ask for it."
    ))
    return {"messages": [llm.invoke([system] + state["messages"])]}

builder = StateGraph(MessagesState)
builder.add_node("agent", call_model)
builder.add_node("tools", ToolNode(TOOLS))
builder.add_edge(START, "agent")
builder.add_conditional_edges("agent", tools_condition)
builder.add_edge("tools", "agent")
graph = builder.compile(checkpointer=InMemorySaver())