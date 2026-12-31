from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver

class State(TypedDict):
    messages: list

def chat_node(state: State) -> State:
    last = state["messages"][-1]
    return {"messages": state["messages"]+[f"echo: {last}"]}

graph = StateGraph(State)
graph.add_node("chat", chat_node)
graph.add_edge(START, "chat")
graph.add_edge("chat", END)

# 1. Create a checkpointer (MemorSaver keeps state in RAM - swap for a database-backed one like SqlliteSaver or PostgresSaver in production)
checkpointer = MemorySaver()
app = graph.compile(checkpointer=checkpointer)

# 2. Every call needs a thread_id - this is what ties to a saved history
config = {"configurable": {"thread_id":"user-123"}}

r1=app.invoke({"messages": ["hello"]}, config=config)
print("Turn 1:", r1["messages"])
# Turn 1:['hello', 'echo: hello']

# 3. Call again with SAME thread_id - LangGraph automatically restores the saved state, so this continues the same "conversation"
r2=app.invoke({"messages":r1["messages"]+["how are you"]}, config = config)
print("Turn 2:", r2["messages"])
#Turn 2: ['hello', 'echo: hello', 'how are you', 'echo: how are you']

#4.You can also inspect the saved state directly at any time
state=app.get_state(config)
print("Current state", state.values)