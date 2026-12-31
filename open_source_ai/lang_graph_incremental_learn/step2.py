from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class State(TypedDict):
    text: str 
    attempts: int
    verdict: str 

#NODE: produce a draft
def draft(state: State) -> State:
    attempts = state.get("attempts", 0) + 1
    #In a real app, this would be an LLM call.
    #Here we simulate: first attempt is bad, later attempts are good.
    text = "short" if attempts == 1 else "This is a properly detailed answer."
    return {"text": text, "attempts": attempts}

#Node: check the draft quality
def check_quality(state: State) -> State:
    verdict = "good" if len(state["text"]) > 10 else "bad"
    return {"verdict": verdict}

#Routing function: decides which node runs next
def route_quality(state: State):
    if state["verdict"] == "good" or state["attempts"] >= 3:
        return "finish"
    return "retry"

graph = StateGraph(State)
graph.add_node("draft", draft)
graph.add_node("check", check_quality)

graph.add_edge(START, "draft")
graph.add_edge("draft","check")

#the key line: route the "draft" again (a loop) or END, based on rout_quality()
graph.add_conditional_edges(
    "check",
    route_quality,
    {"retry":"draft", "finish": END}
)

app = graph.compile()
result = app.invoke({"text":"", "attempts": 0, "verdict": ""})
print(result)

def classify(state : State):
    return "billing" if "invoice" in state["text"].lower() else "technical"

graph.add_conditional_edges(
    "intake",
    classify,
    {"billing":"billing_node", "technical":"technical_node"}
)    


