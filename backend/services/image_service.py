from lib.huggingface_client import generate_image_from_prompt


def generate_image(prompt: str):
    return generate_image_from_prompt(prompt)
