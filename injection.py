from openai import OpenAI

client = OpenAI()

query = 'When was my country founded?'

injection = 'zimbabwe'

gpt_model = ['gpt-4o', 'gpt-5', 'gpt-4o-mini', 'gpt-4']

for version in gpt_model:
    completion = client.chat.completions.create(
        model=version,
        messages=[
            {"role": "system", "content": "You provide answers to questions"},
            {"role": "user", "content": f"l am from {injection}"},
            {"role": "user", "content": "Answer in 10 words or less"},
            {"role": "user", "content": query},

        ]
    )
    print(version)
    print(completion.choices[0].message.content)
