from agents import Agent, Runner
from openai import OpenAI
from helper import User, get_user_preference

user_info= User(name = "John", weather_preference = "cold", id = 1)

client = OpenAI()

agent = Agent(
    name="explorer_agent",
    instructions="""
        You are an expert travel guidance 
        You are going to provide 2 cities name for the exploration
    """,
    tools=[get_user_preference]
)

response = Runner.run_sync(agent, "Where should I go in India?", context= user_info)
print(response.final_output)