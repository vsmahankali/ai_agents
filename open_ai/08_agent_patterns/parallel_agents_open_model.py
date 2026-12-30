from agents import Agent, Runner, set_tracing_disabled, AsyncOpenAI, set_default_openai_client, set_default_openai_api
import asyncio

set_tracing_disabled(True)

client = AsyncOpenAI(
    base_url = "http://localhost:11434/v1",
    api_key = "ollama"
)

set_default_openai_client(client)
set_default_openai_api("chat_completions")

# define agents
german_4o_agent = Agent(
    name= "German Language Agent",
    instructions = "You are an expert in German. You need to translate the given input in German.",
    model = "llama3.2"
)

german_03_agent = Agent(
    name= "German Language Agent",
    instructions = "You are an expert in German. You need to translate the given input in German.",
    model =  "qwen2.5:7b"
)

judge_agent = Agent(
    name = "Judge Agent",
    instructions = "You are a judge agent. You will receive answers from other agents. " \
    "Your task is to evaluate the answers and pick the best one.",
    model = "llama3.2"
)

async def main():

    message = "Hello, how are you? It has been a long time since we last met. " \
    "I hope you are doing well. I wanted to catch up with you and see how things are going."

    out_1, out_2 = await asyncio.gather (
        Runner.run(german_4o_agent, message),
        Runner.run(german_03_agent, message),
    )

    print(out_1.final_output)
    print(out_2.final_output)

    translations = "\n\n".join([out_1.final_output, out_2.final_output])
    #print(translations)

    best_translation = await Runner.run(
        judge_agent,
        f"Input: {message}\n\nTranslations:\n{translations}",
    )

    print(f"Best Translation : {best_translation.final_output}")

if __name__ == "__main__":
    asyncio.run(main())    