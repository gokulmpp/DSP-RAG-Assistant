import os

from dotenv import load_dotenv
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams


# Load environment variables
load_dotenv()

# Get Qdrant credentials
qdrant_url = os.getenv("QDRANT_URL")
qdrant_api_key = os.getenv("QDRANT_API_KEY")

# Connect to Qdrant
client = QdrantClient(
    url=qdrant_url,
    api_key=qdrant_api_key
)

# Collection name
collection_name = "dsp_knowledge"

# Create collection
client.create_collection(
    collection_name=collection_name,
    vectors_config=VectorParams(
        size=384,
        distance=Distance.COSINE
    )
)

print(f"Collection '{collection_name}' created successfully!")