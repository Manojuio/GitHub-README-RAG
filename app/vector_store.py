import faiss
import numpy as np

class VectorStore:
    def __init__(self, dimension: int):
        self.dimension = dimension
        self.index = faiss.IndexFlatIP(dimension)
        
    def add(self, embeddings: np.ndarray):
        """Adds a batch of vectors to the FAISS index.
        """
        faiss.normalize_L2(embeddings)
        self.index.add(embeddings)

    def search(self, query_vector: np.ndarray, top_k: int = 3):
        """Searches for the top_k most similar vectors to the query_vector."""
        query_vector = query_vector.reshape(1,-1)
        faiss.normalize_L2(query_vector)

        scores,indices = self.index.search(query_vector, top_k)
        return scores[0], indices[0]
   
