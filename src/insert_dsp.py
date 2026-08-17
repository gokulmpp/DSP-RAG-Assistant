import os

from dotenv import load_dotenv
from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct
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

# Our first DSP knowledge
documents = [
    "FFT converts a signal from time domain to frequency domain.",
    "Sampling converts a continuous-time signal into discrete samples.",
    "Aliasing occurs when a signal is sampled below the Nyquist rate.",
    "FIR filters have a finite-duration impulse response.",
    "IIR filters use feedback and can have an infinite-duration impulse response."
]

# Convert documents into embeddings
embeddings = model.encode(documents)

# Create Qdrant points
points = []

for i, (document, embedding) in enumerate(zip(documents, embeddings)):
    points.append(
        PointStruct(
            id=i,
            vector=embedding.tolist(),
            payload={
                "text": document
            }
        )
    )

# Upload points to Qdrant
client.upsert(
    collection_name="dsp_knowledge",
    points=points
)

print(f"Inserted {len(points)} DSP documents into Qdrant!")