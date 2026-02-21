from sentence_transformers import SentenceTransformer
import numpy as np


class Embedder:
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def embed_text(self,texts):
        """converts a list of texts into their corresponding embeddings using the SentenceTransformer model.
        """
        embeddings = self.model.encode(texts, convert_to_numpy=True,normalize_embeddings=False)
        return embeddings
    def embed_query(self,query):
        """converts a single query into its corresponding embedding using the SentenceTransformer model.
        """
        embedding = self.model.encode([query], convert_to_numpy=True,normalize_embeddings=False)
        return embedding[0]