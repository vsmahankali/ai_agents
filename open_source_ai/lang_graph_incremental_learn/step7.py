from typing import TypedDict

from langchain_ollama import ChatOllama
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import StateGraph, START, END
from langgraph.types import Command, interrupt

llm = ChatOllama(model="llama3.2", temperature=0)

class State(TypedDict):
    order_amount: int
    approved: bool
    result: str
    message: str

def check_amount(state: State):
    return {}

def route_amount(state: State):
    return "human_approval" if state["order_amount"] > 1000 else "auto_approve"

def human_approval(state: State):
    decision = interrupt({"question":"Approve this order?", "order_amount":state["order_amount"]})
    approved = decision is True
    status = "Approved manually" if approved else "Rejected"
    return {"approved":approved, "result":f"{status}:${state["order_amount"]}"}

def auto_approve(state: State):
    return {"approved": True, "result":f"Auto-approved:${state["order_amount"]}"}

def write_message(state: State):
    reply = llm.invoke(
        "Write a one-sentance message to a customer about their order."
        f"Status: {state['result']}. Do not invert any other details."
    )
    return {"message":reply.content}

graph=StateGraph(State)
graph.add_node("check", check_amount)
graph.add_node("human_approval", human_approval)
graph.add_node("auto_approve", auto_approve)
graph.add_node("write_message", write_message)

graph.add_edge(START, "check")
graph.add_conditional_edges("check", route_amount,[
    "human_approval", "auto_approve"
])
graph.add_edge("human_approval", "write_message")
graph.add_edge("auto_approve", "write_message")
graph.add_edge("write_message", END)

app = graph.compile(checkpointer=MemorySaver())

def run_order(order_id:str, amount:int):
    config = {"configurable":{"thread_id":order_id}}
    result = app.invoke({"order_amount": amount}, config=config)

    if "__interrupt__" in result:
        print("Paused:", result["__interrupt__"][0].value)
        answer = input("Approve? (y/n): ").strip().lower()
        result = app.invoke(Command(resume=answer in ("y", "yes", "Y")), config=config)

    print(result["result"])
    print(result["message"],"\n")

if __name__ == "__main__":
    run_order("order-1", 5000)
    run_order("order-2", 10)
