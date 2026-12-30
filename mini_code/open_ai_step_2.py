from openai import OpenAI

messages=[]

client = OpenAI(
        base_url="https://us.api.openai.com/v1",
        api_key=""
    )

while True:
    user_input = input("You:")
    if user_input.strip().lower() in ("exit", "quit"):
        break

    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="gpt-6-luna",
        messages=messages,
    )

    reply = response.choices[0].message.content
    messages.append({"role": "assistant", "content": reply})
    print("Bot:", reply)