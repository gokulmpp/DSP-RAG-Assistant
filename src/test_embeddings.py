from sentence_transformers import SentenceTransformer

# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Some DSP sentences
sentences = [
    "FFT converts a signal from time domain to frequency domain.",
    "Fast Fourier Transform is used to analyze frequency components.",
    "A resistor limits current in an electrical circuit."
]

# Convert sentences into embeddings
embeddings = model.encode(sentences)

# Display information
for i, embedding in enumerate(embeddings):
    print(f"Sentence {i + 1}")
    print(f"Vector size: {len(embedding)}")
    print(f"First 5 values: {embedding[:5]}")
    print()