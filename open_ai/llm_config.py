from agents import AsyncOpenAI, OpenAIChatCompletionsModel, set_tracing_disabled

BASE_URL   = "http://localhost:11434/v1"
API_KEY    = "ollama"
MODEL_NAME = "llama3.2"
#"qwen2.5:7b" "llama3.2"

set_tracing_disabled(True)

client = AsyncOpenAI(base_url=BASE_URL, api_key=API_KEY)

model = OpenAIChatCompletionsModel(model=MODEL_NAME, openai_client=client)