from openai import OpenAI
from agent.config import API_KEY, BASE_URL

client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL,
    max_retries=5,
    timeout=60.0,
)