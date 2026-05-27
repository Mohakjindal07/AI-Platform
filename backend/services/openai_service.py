import os

from openai import OpenAI

from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


# NORMAL RESPONSE

def ask_gpt(prompt: str):

    response = client.chat.completions.create(

        model="meta-llama/llama-3.1-8b-instruct",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]

    )

    return response.choices[0].message.content


# STREAMING RESPONSE

def ask_gpt_stream(prompt: str):

    stream = client.chat.completions.create(

        model="meta-llama/llama-3.1-8b-instruct",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        stream=True

    )

    for chunk in stream:

        if (
            chunk.choices
            and chunk.choices[0].delta.content
        ):

            yield chunk.choices[0].delta.content
            