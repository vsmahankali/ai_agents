from agents import Agent, Runner
from helper import User, get_user_preference
import sys
sys.path.append(sys.path[0] + "/..")
from llm_config import model

user_info= User(name = "John", weather_preference = "cold", id = 1)


agent = Agent(
    name="explorer_agent",
    instructions="""
        You are an expert travel guidance 
        You are going to provide 2 cities name for the exploration
    """,
    tools=[get_user_preference],
    model = model
)

response = Runner.run_sync(agent, "Where should I go in India?", context= user_info)
print(response.final_output)