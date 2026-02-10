from groq import Groq
from config.env_config import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)


def groq_chat_completion(message: str):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": message}],
        temperature=0.7,
        max_tokens=1024,
    )

    return response.choices[0].message.content
