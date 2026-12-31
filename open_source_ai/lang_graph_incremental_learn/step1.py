from typing import TypedDict
from langgraph.graph import StateGraph, START, END

# 1.shared state, every node can write
class State(TypedDict):
    greeting: str
    name: str
    result: str

#2. Definea node - that takes states and return update
def add_greeting(state: State) -> State:
    return {"result":f"{State['greeting']},{State['name']}!"}

#3. Build the graph
graph = StateGraph(State)
graph.add_node("greet", add_greeting)
graph.add_edge(START,"greet") # START is a built-in entry point
graph.add_edge("greet", END)  # END is a built-in exit point

app = graph.compile()

#4. Run it
result = app.invoke({"greeting":"Hello", "name": "World", "result":""})
print(result)