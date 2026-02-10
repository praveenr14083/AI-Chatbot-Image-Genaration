import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

HF_TOKEN = os.getenv("HF_TOKEN")
HF_IMAGE_URL = os.getenv(
    "HF_IMAGE_URL",
    "https://router.huggingface.co/hf-inference/models/black-forest-labs/FLUX.1-schnell",
)
