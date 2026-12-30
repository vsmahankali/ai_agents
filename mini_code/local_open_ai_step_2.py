from openai import OpenAI

messages=[]

client = OpenAI(
        base_url="http://localhost:11434/v1",
        api_key="ollama"
    )

while True:
    user_input = input("You:")
    if user_input.strip().lower() in ("exit", "quit"):
        break

    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="llama3.2",
        messages=messages,
    )

    reply = response.choices[0].message.content
    messages.append({"role": "assistant", "content": reply})
    print("Bot:", reply)