from app.ingest import load_readme, ReadmenotFoundError
from app.chunker import split_by_headings
from app.embedder import Embedder
from app.vector_store import VectorStore
from app.llm import GroqLLM
import numpy as np
def main():
    print("Starting README processing and question answering...")
    repo_path = "data/repos"
    #ingest
    readme_content = load_readme(repo_path)
    print("README content loaded successfully:")
    #chunk
    chunks = split_by_headings(readme_content)
    print(f"Generated {len(chunks)} chunks from README.")
    texts = [chunk["content"] for chunk in chunks]

    #embed

    embedder = Embedder()
    embeddings = embedder.embed_text(texts)
    print("Generated embeddings for all chunks.")

    #vector store

    vector_store = VectorStore(dimension=embeddings.shape[1])
    vector_store.add(embeddings)
    print("Added embeddings to vector store.")

    #llm
    llm = GroqLLM()
    print("ASK ME ANYTHING ABOUT THE README! (type 'exit' to quit)")
    while True:
        query = input("Your question: ")
        if query.lower() == "exit":
            print("Exiting. Goodbye!")
            break

        query_vec = embedder.embed_query(query)
        scores, indices = vector_store.search(query_vec, top_k=3)
        retrieved_chunks = "\n\n".join([texts[i] for i in indices])
       
        context = '\n\n'.join(retrieved_chunks.split('\n\n')[:3])  # Limit context to first 3 chunks
        response = llm.generate(context, query)
        print("===ANSWER===")
        print(response)
        print("============")

if __name__ == "__main__":
    main()