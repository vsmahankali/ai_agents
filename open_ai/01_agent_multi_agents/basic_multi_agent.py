from agents import Agent, Runner
from openai import OpenAI

client = OpenAI()

#python agent
python_agent = Agent(
    name="python_agent",
    instructions = "You are an expoert in Python programming language.",
    handoff_description="Specialist in Python programming language",
    model = "gpt-6-luna"
)

#java agent
java_agent = Agent(
    name="java_agent",
    instructions = "You are an expoert in Java programming language.",
    handoff_description="Specialist in Java programming language",
    model = "gpt-6-luna"
)

routing_agent = Agent(
    name="routing_agent",
    instructions=" You need to determine  which agent to use based on the given query",
    handoff=[python_agent,java_agent],
    model = "gpt-6-luna"
)

response = Runner.run_sync(routing_agent, " How to handle exceptions in java?")

print (response.final_output)