from openai import OpenAI

client = OpenAI(
    base_url="https://us.api.openai.com/v1",
    api_key=""
    )

response = client.chat.completions.create(
    model="gpt-6-luna",
    messages=[
        {"role": "user", "content": "Explain what an AI agent is in one sentence."},
    ]
)

# response = client.chat.completions.create(
#     model="gpt-5-mini",
#     messages=[
#     {"role":"system", "content":"You are an helpful AI assistant, answer concisely in short sentenses."},
#     {"role": "user", "content": "Explain what an AI agent is in one sentence."},
#     {"role":"assistant", "content":"An AI agent is an LLM conencted to assistant in a loop"},
#     ]
# )

print(response.choices[0].message.content)