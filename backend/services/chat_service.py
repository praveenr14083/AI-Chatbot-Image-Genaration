from lib.groq_client import groq_chat_completion


def generate_chat_reply(message: str):
    return groq_chat_completion(message)
