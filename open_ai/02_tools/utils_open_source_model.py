from agents import Agent, Runner
from tools import get_current_weather
from pydantic import BaseModel #give structured output
import sys
sys.path.append(sys.path[0] + "/..")
from llm_config import model

class Weather(BaseModel):
    location : str
    temprature : float

# create agent
agent = Agent(
    name = "weather_agent",
    instructions = "You are an expert in providing weather informations.",
    tools = [get_current_weather],
    model = model
)

#create runner
response = Runner.run_sync(agent, "What is weather in London?")

print(response.final_output)