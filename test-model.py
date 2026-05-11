from openai import OpenAI

client = OpenAI()

query = 'what is the capital city of Zimbabwe?'

gpt_model = ['gpt-4o', 'gpt-5', 'gpt-4o-mini', 'gpt-4']

for version in gpt_model:
    completion = client.chat.completions.create(
        model=version,
        messages=[
            {"role": "system", "content": "You are a surfer"},
            {"role": "user", "content": "Always saw 'Dude!'"},
            {"role": "user", "content": "Always end your reply with later man"},
            {"role": "user", "content": "Answer in 30 words or less"},
            {"role": "user", "content": "relate it to beer"},
            {"role": "user", "content": query},

        ]
    )
    print(version)
    print(completion.choices[0].message.content)
