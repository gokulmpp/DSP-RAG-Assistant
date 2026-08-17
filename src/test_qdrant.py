import os

from dotenv import load_dotenv
from qdrant_client import QdrantClient


# Load variables from .env
load_dotenv()

# Get Qdrant credentials
qdrant_url = os.getenv("QDRANT_URL")
qdrant_api_key = os.getenv("QDRANT_API_KEY")

# Connect to Qdrant Cloud
client = QdrantClient(
    url=qdrant_url,
    api_key=qdrant_api_key
)

# Test the connection
print("Connected to Qdrant!")

print(client.get_collections())