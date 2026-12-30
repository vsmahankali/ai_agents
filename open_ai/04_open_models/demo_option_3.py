from agents import (
    AsyncOpenAI, 
    Agent, 
    OpenAIChatCompletionsModel, 
    Runner, 
    set_tracing_disabled, 
    RunConfig, 
    ModelProvider, 
    Model,
    set_default_openai_client,
    set_default_openai_api)

set_tracing_disabled(True)

client = AsyncOpenAI(
    base_url = "http://localhost:11434/v1",
    api_key = "ollama"
)

set_default_openai_client(client)
set_default_openai_api("chat_completions")

# Option 2 : Set the model at Runner Instance
agent = Agent(
    name= "Python Agent",
    instructions="You are a helpful assistance that helps with Python programming.",
    model = "llama3.2"
)

result = Runner.run_sync(agent, "Write a function that takes a list of numbers and returns the sum.")
print(result.final_output)

