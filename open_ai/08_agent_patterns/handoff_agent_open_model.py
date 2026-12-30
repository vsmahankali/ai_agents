from agents import Agent, Runner
import sys
sys.path.append(sys.path[0] + "/..")
from llm_config import model

#python agent
python_agent = Agent(
    name="python_agent",
    instructions = "You are an expoert in Python programming language.",
    handoff_description="Specialist in Python programming language",
    model = model
)

#java agent
java_agent = Agent(
    name="java_agent",
    instructions = "You are an expoert in Java programming language.",
    handoff_description="Specialist in Java programming language",
    model = model
)

routing_agent = Agent(
    name="routing_agent",
    instructions=" You need to determine  which agent to use based on the given query",
    handoffs=[python_agent,java_agent],
    model = model
)

response = Runner.run_sync(routing_agent, "How to handle exceptions in Java?")

print (response.final_output)