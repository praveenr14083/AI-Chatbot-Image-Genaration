import requests
from config.env_config import HF_TOKEN, HF_IMAGE_URL


def generate_image_from_prompt(prompt: str):

    headers = {
        "Authorization": f"Bearer {HF_TOKEN}",
        "Accept": "image/png",
        "Content-Type": "application/json",
    }

    payload = {
        "inputs": prompt,
        "parameters": {"num_inference_steps": 4, "guidance_scale": 7.5},
    }

    response = requests.post(HF_IMAGE_URL, headers=headers, json=payload, timeout=120)

    response.raise_for_status()

    return response.content
