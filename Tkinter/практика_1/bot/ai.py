from g4f import Client

client = Client()

response = client.chat.completions.create(
    model='auto',
    messages=[
        {
            'role': 'user',
            'content': 'Как будет по-испански ПРИВЕТ КАК ДЕЛА'
        }
    ],
    web_search=False
)

answer = response.choices[0].message.content

print(answer)