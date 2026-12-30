from agents import AsyncOpenAI, Agent, OpenAIChatCompletionsModel, Runner, set_tracing_disabled, RunConfig, ModelProvider, Model

set_tracing_disabled(True)

client = AsyncOpenAI(
    base_url = "http://localhost:11434/v1"
)

class CustomModelProvider(ModelProvider):
    def get_model(self, model_name: str | None)-> Model:
        return OpenAIChatCompletionsModel(
        model = "llama3.2",
        openai_client = client
    )

CUSTOM_MODEL_PROVIDER = CustomModelProvider()

# Option 2 : Set the model at Runner Instance
agent = Agent(
    name= "Python Agent",
    instructions="You are a helpful assistance that helps with Python programming."
)

result = Runner.run_sync(agent, "Write a function that takes a list of numbers and returns the sum.",
                         run_config= RunConfig(model_provider=CUSTOM_MODEL_PROVIDER))
print(result.final_output)

