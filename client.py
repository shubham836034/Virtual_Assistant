from openai import OpenAI

# Make sure to install openai: pip install openai

# Create client using OpenRouter endpoint
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="<YOUR_OPENROUTER_API_KEY>",
)

# Create chat completion
completion = client.chat.completions.create(
    model="deepseek/deepseek-r1:free"
    messages=[
        {"role": "system", "content": "You are a virtual assistant named Hello skilled in general tasks like Alexa and Google Assistant."},
        {"role": "user", "content": " friends talking"}
    ]
)

# Print model reply
print(completion.choices[0].message.content)
