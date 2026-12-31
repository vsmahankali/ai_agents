from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    task: str 
    next_agent: str 
    result: str

# The supervisor decides which specialist should handle the task
# In a real app, replace this simple keyword check with an LLM call that reads the task and pciks an agent name from a fixed list
def supervisor(state: State) -> State:
    task = state["task"].lower()
    if "math" in task or "calculate" in task:
        return {"next_agent":"math_agent"}
    elif "write" in task or "easy" in task:
        return {"next_agent":"writer_agent"}
    else:
        return {"next_agent":"END"}

def route_supervisor(state: State):
    return state["next_agent"]

#specialist agents - each is narowly focused
def math_agent(state: State) -> State:
    #In a real app: an LLM with a calculator tool, and a prompt focued only on math
    return {"return":"Math agent computed 42", "next_agent":"END"}

def writer_agent(state: State) -> State:
    #In a real app: an LLM prompted specifically for writing tasks
    return {"result":"Writer agent drafted: 'Once upon a time.....'", "next_agent":"END"}

graph=StateGraph(State)
graph.add_node("supervisor", supervisor)
graph.add_node("math_agent",math_agent)
graph.add_node("writer_agent",writer_agent)

graph.add_edge(START, "supervisor")
graph.add_conditional_edges("supervisor", route_supervisor,{
    "math_agent":"math_agent","writer_agent":"writer_agent", "END":END
})

graph.add_edge("math_agent", END)
graph.add_edge("writer_agent", END)

app = graph.compile()

print(app.invoke({"task":"calculate 6 times 7", "next_agent":"", "result":""}))
# {'task':'calculate 6 times 7', 'next_agent':'END', 'result':'Math agent computed 42'}

print(app.invoke({"task":"write a short essay about the sea","next_agent":"", "result":""}))
# {'task': 'write a short essay about the sea', 'next_agent': 'END', 'result': "Writer agent drafted: '...'"}