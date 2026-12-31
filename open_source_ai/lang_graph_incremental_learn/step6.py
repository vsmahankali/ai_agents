from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver

class State(TypedDict):
    order_amount: int
    result: str

def check_amount(state: State) -> State:
    return {}

def route_amount(state: State):
    if state["order_amount"] > 1000:
        return "needs_approval" 
    else:
        return "auto_approve"

def human_approval(state: State) -> State:
    return {"result": f"Approved manually: ${state['order_amount']}"}

def auto_approve(state: State) -> State:
    return {"result": f"Auto-approved: ${state['order_amount']}"}

graph = StateGraph(State)
graph.add_node("check", check_amount)
graph.add_node("human_approval", human_approval)
graph.add_node("auto_approve", auto_approve)
graph.add_edge(START, "check")

graph.add_conditional_edges("check", route_amount,{
    "needs_approval":"human_approval",
    "auto_approve":"auto_approve"
})
graph.add_edge("human_approval", END)
graph.add_edge("auto_approve", END)

checkpointer = MemorySaver()
# interrupt_before pauses the graph right before this node runs
app = graph.compile(checkpointer=checkpointer, interrupt_before=["human_approval"])

config = {"configurable":{"thread_id":"order-1"}}

# Large order — the graph will pause before human_approval
result = app.invoke({"order_amount": 5000, "result": ""}, config=config)
state = app.get_state(config)
print("Paused. Next node:", state.next)   # ('human_approval',)
# ... later, once a human has actually clicked "approve" in your UI ...
result2 = app.invoke(None, config=config)  # passing None resumes from the saved checkpoint
print(result2)
# {'order_amount': 5000, 'result': 'Approved manually: $5000'}