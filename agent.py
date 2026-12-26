from dotenv import load_dotenv
import requests
import base64
import uuid
import os 
load_dotenv()


from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain.tools import tool 
from tavily import TavilyClient

tavily_client = TavilyClient(api_key = os.getenv("TAVILY_API_KEY"))

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")


@tool
def SurfInternet(query: str) -> str:
    """Search the internet for the latest and current information."""

    print("Tavily searching:", query)

    result = tavily_client.search(
        query=query,
        topic="general",
        search_depth="advanced",
        max_results=5,
        include_answer=True
    )

    return str(result)

@tool
def generateandSendImage(prompt: str) -> str:
    """Use this tool to generate an image from a user's text prompt."""

    account_id = os.getenv("CLOUDFLARE_ACCOUNT_ID")
    api_token = os.getenv("CLOUDFLARE_API_TOKEN")

    url = f"https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run/@cf/black-forest-labs/flux-1-schnell"

    headers = {
        "Authorization": f"Bearer {api_token}",
        "Content-Type": "application/json"
    }

    payload = {
        "prompt": prompt,
        "steps": 4
    }

    response = requests.post(
        url,
        headers=headers,
        json=payload,
        timeout=180
    )

    response.raise_for_status()

    result = response.json()

    image_data = result["result"]["image"]

    image_bytes = base64.b64decode(image_data)

    os.makedirs("generated_images", exist_ok=True)

    image_path = os.path.join(
        "generated_images",
        f"{uuid.uuid4().hex}.jpg"
    )

    with open(image_path, "wb") as image_file:
        image_file.write(image_bytes)

    return f"IMAGE_FILE: {image_path}"



agent = create_agent(
    model=model,
    tools=[SurfInternet, generateandSendImage],
    system_prompt="""
    You are a helpful AI assistant.

    Use SurfInternet for current information.

    Use generateandSendImage whenever the user
    requests image generation.
    """
)