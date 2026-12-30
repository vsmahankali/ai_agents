from agents import Agent, Runner
from tools import get_current_weather
from openai import OpenAI

client = OpenAI()

# create agent
agent = Agent(
    name = "weather_agent",
    instructions = "You are an expert in providing weather informations.",
    tools = [get_current_weather]

)

#create runner
response = Runner.run_sync(agent, "What is weather in London?")

print(response.final_output)