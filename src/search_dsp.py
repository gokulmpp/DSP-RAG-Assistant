import os

from dotenv import load_dotenv
from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer


# Load environment variables
load_dotenv()

# Connect to Qdrant
client = QdrantClient(
    url=os.getenv("QDRANT_URL"),
    api_key=os.getenv("QDRANT_API_KEY")
)

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# User question
question = "What happens if a signal is sampled below the required rate?"

# Convert question into an embedding
question_vector = model.encode(question).tolist()

# Search Qdrant
results = client.query_points(
    collection_name="dsp_knowledge",
    query=question_vector,
    limit=3
).points

# Display results
print("\nQuestion:")
print(question)

print("\nRelevant DSP knowledge:\n")

for result in results:
    print(f"Score: {result.score:.4f}")
    print(f"Text: {result.payload['text']}")
    print()