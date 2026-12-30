from agents import Agent, OpenAIChatCompletionsModel, Runner
from openai import AsyncAzureOpenAI
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

api_key=os.getenv("azure_open_api_key")

# client
client = AsyncAzureOpenAI(
    api_version    = "2024-12-01-preview",
    azure_endpoint = "https://az-openai-XXXX.openai.azure.com/",
    api_key        = api_key
)

agent = Agent(
    name = "Explorer Agent",
    instructions = "You are an explorer agent which helps in identifying the best 2 mysterious places to visit",
    model = OpenAIChatCompletionsModel(
        openai_client= client,
        model = "gpt-4O-mini" #deploment_name
    )
)

response = Runner.run_sync(agent, "I am in India. Suggest some places to visit.")
print(response.final_output)