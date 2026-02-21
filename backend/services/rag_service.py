from app.github_fetcher import GitHubFetcher
from app.chunker import split_by_headings
from app.embedder import Embedder
from app.vector_store import VectorStore
from app.llm import GroqLLM
import numpy as np

class RAGService:
    def __init__(self):
        self.embedder = Embedder()
        self.vector_store = None
        self.texts = None
        self.llm = GroqLLM()
    def load_repo(self,repo_url:str):
        readme = GitHubFetcher.fetch_readme(repo_url)
        chunks = split_by_headings(readme)
        self.texts = [chunk["content"] for chunk in chunks]
        embeddings = self.embedder.embed_text(self.texts)
        self.vector_store = VectorStore(dimension=embeddings.shape[1])
        self.vector_store.add(embeddings)
    def ask(self,question:str):
        if not self.vector_store:
            raise Exception("Repository not loaded. Please load a repository first.")
        query_vec = self.embedder.embed_query(question)
        scores, indices = self.vector_store.search(query_vec, top_k=3)
        context = "\n\n".join([self.texts[idx] for idx in indices])
        return self.llm.generate(question, context)