from langgraph.graph import StateGraph, MessagesState, START, END
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
#from langchain.chat_models import init_chat_model
from langchain_ollama import ChatOllama
import requests

# doc string a model can read
@tool
def get_weather(city: str) -> str:
    """Get the current weather for a city"""
    return f"It's sunny and 25C in {city}"

tools=[get_weather]
tool_node=ToolNode(tools)

 #2. The "model" node - in a real app, replace this with a call to LLM
 # bound to the tools (e.g. llm.bind_tools(tools)). The model decides on its own weather to call a tools or answer directly

llm = ChatOllama(model="llama3.2", temperature=0) #init_chat_model("anthropic:claude-sonnet-5-6")
llm_with_tools = llm.bind_tools(tools)

def call_model(state: MessagesState):
    response = llm_with_tools.invoke(state["messages"])
    return {"messages":[response]}

#3.Wire the graph : model -> (tools if it wants to call one, else END-> model -> ....)
graph=StateGraph(MessagesState)
graph.add_node("model", call_model)
graph.add_node("tools", tool_node)

graph.add_edge(START, "model")
graph.add_conditional_edges("model", tools_condition) #routes to "tools" or NEED automatically
graph.add_edge("tools", "model") #after the tool runs, go back to the model to continue reasoning

app=graph.compile()

result = app.invoke({"messages":[HumanMessage(content="What's the weather in Paris?")]})

for m in result["messages"]:
    print(type(m).__name__,"-", m.content)
    #m.pretty_print()