from agents import Agent, Runner
from openai import OpenAI

client = OpenAI()

agent = Agent(
    name="python_agent",
    instructions = "You are an expert in Python programming language.",
    model = "gpt-6-luna"
)

response = Runner.run_sync(agent, " How to handle exceptions in Python?")

print (response.final_output);