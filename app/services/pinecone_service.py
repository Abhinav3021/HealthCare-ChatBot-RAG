import os
from pinecone import Pinecone, ServerlessSpec
from dotenv import load_dotenv
from app.services.embedding_service import get_embedding
import time

load_dotenv()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
INDEX_NAME = os.getenv("PINECONE_INDEX_NAME")

# Initialize Pinecone
pc = Pinecone(api_key=PINECONE_API_KEY)

# Create index if not exists
existing_indexes = [index["name"] for index in pc.list_indexes()]

if INDEX_NAME not in existing_indexes:
    pc.create_index(
        name=INDEX_NAME,
        dimension=384,
        metric="cosine",
        spec=ServerlessSpec(
            cloud="aws",
            region="us-east-1"
        )
    )
while not pc.describe_index(INDEX_NAME).status["ready"]:
    time.sleep(1)
    
index = pc.Index(INDEX_NAME)


def upsert_documents(docs):
    vectors = []

    for i, doc in enumerate(docs):
        embedding = get_embedding(doc)

        vectors.append({
            "id": str(i),
            "values": embedding,
            "metadata": {"text": doc}
        })

    index.upsert(vectors=vectors)


def query_pinecone(query: str, top_k=3):
    query_embedding = get_embedding(query)

    results = index.query(
        vector=query_embedding,
        top_k=top_k,
        include_metadata=True
    )

    return [match["metadata"]["text"] for match in results["matches"]]