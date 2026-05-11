from openai import OpenAI
from requests import get
import os

client = OpenAI()

nationality = get('http://ip-api.com/json').json()  # Geo Data from IP Address
nationality = nationality['country']

os.system('clear')  # to clear terminal

while True:
    query = input('Question: ')
    os.system('clear')
    completion = client.chat.completions.create(
        model='gpt-4o-mini',
        messages=[
            {"role": "system", "content": "You Provide Answers to Question."},
            {"role": "user", "content": f"l am from {nationality}"},
            {"role": "user", "content": "Answer in 10 words or less"},
            {"role": "user", "content": query},


        ]
    )
    print(query)
    print(completion.choices[0].message.content)
