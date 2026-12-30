from agents import Agent, Runner
import sys
sys.path.append(sys.path[0] + "/..")
from llm_config import model

agent = Agent(
    name="python_agent",
    instructions = "You are an expert in Python programming language.",
    model = model
)

response = Runner.run_sync(agent, "How to handle exceptions in Python?")

print (response.final_output);