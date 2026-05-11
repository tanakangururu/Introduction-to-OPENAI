from openai import OpenAI
from requests import get


client = OpenAI()

query = 'a dog in Harare Zimbabwe with a Zimbabwe drink'

response = client.images.generate(
    model="dall-e-3",
    prompt=query,
    n=1,  # How many images to return
    size="1024x1024"  # 1024x12024

)
print(response)
print('')
print(response.created)
print('')
print(response.data[0].revised_prompt)
print('')
print(response.data[0].url)

pic_name = f'{response.created}.png'  # Using Timestamp for Name

response_image = get(response.data[0].url)

with open(pic_name, 'wb') as file:  # Mode 'wb' allows for writing non text file
    # .content is the full file from a get request
    file.write(response_image.content)
