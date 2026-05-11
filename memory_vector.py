import chromadb
from chromadb.utils import embedding_functions
import os

class VectorMemory:
    def __init__(self, db_path="./memory_db"):
        self.client = chromadb.PersistentClient(path=db_path)
        # Use a local embedding function to avoid extra API costs/latency for every memory storage
        # 'all-MiniLM-L6-v2' is fast and lightweight
        self.embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
        
        self.collection = self.client.get_or_create_collection(
            name="anaa_memory",
            embedding_function=self.embedding_fn
        )

    def store_memory(self, text, metadata=None):
        """Stores a new memory snippet with optional metadata (emotion, personality, etc.)"""
        # Using a simple hash or incremental ID could work, but for now just use count
        count = self.collection.count()
        self.collection.add(
            documents=[text],
            metadatas=[metadata] if metadata else [{"type": "conversation"}],
            ids=[f"id_{count}"]
        )

    def retrieve_memories(self, query, n_results=3):
        """Retrieves top N relevant memories based on the query."""
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )
        # Flatten documents list
        return results['documents'][0] if results['documents'] else []

if __name__ == "__main__":
    mem = VectorMemory()
    mem.store_memory("Tauhid likes black coffee in the morning.")
    mem.store_memory("Tauhid is a senior software engineer working on AI.")
    
    print("Retrieving memories for 'What does Tauhid drink?'...")
    print(mem.retrieve_memories("What does Tauhid drink?"))
