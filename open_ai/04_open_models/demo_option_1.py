from agents import AsyncOpenAI, Agent, OpenAIChatCompletionsModel, Runner, set_tracing_disabled

set_tracing_disabled(True)

client = AsyncOpenAI(
    base_url = "http://localhost:11434/v1"
)

# Option 1 : Set the model at Agent Instance
agent = Agent(
    name= "Python Agent",
    instructions="You are a helpful assistance that helps with Python programming.",
    model = OpenAIChatCompletionsModel(
        model = "llama3.2",
        openai_client = client
    )
)

result = Runner.run_sync(agent, "Write a function that takes a list of numbers and returns the sum.")
print(result.final_output)

