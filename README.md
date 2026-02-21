# GitHub-README-RAG

A minimal Retrieval-Augmented Generation (RAG) system that answers questions about a GitHub repository's README using:

- Custom chunking
- Sentence-transformer embeddings
- FAISS vector search
- Groq (LLaMA 3) for grounded generation

This project is built from scratch without using high-level RAG frameworks like LangChain or LlamaIndex.

---

## 🚀 Architecture

README → Chunk → Embed → FAISS → Retrieve (Top-3) → Groq → Answer

### Components

- **Chunking**: Markdown-aware hierarchical splitting with size control
- **Embedding Model**: `all-MiniLM-L6-v2`
- **Vector Store**: FAISS (cosine similarity)
- **LLM**: Groq (LLaMA 3 70B)
- **Hallucination Control**: Strict grounding prompt

---

## 📂 Project Structure


app/
├── ingest.py
├── chunker.py
├── embedder.py
├── vector_store.py
└── llm.py

main.py
requirements.txt
.env.example


---

## ⚙️ Setup

### 1️⃣ Clone the repository


git clone https://github.com/Manojuio/GitHub-README-RAG.git

cd GitHub-README-RAG


### 2️⃣ Create virtual environment


python -m venv venv
venv\Scripts\activate # Windows


### 3️⃣ Install dependencies


pip install -r requirements.txt


### 4️⃣ Add Groq API key

Create a `.env` file:


GROQ_API_KEY=your_api_key_here


---

## 🧠 Usage

Run:


python main.py


Then:

- Provide path to a repository folder containing a README
- Ask questions about the repository
- Type `exit` to quit

---

## 🔍 Example Questions

- What technologies are used?
- What is this project about?
- How do I install it?
- Does this project use Redis?

If information is not found in the README, the system responds:


Not found in the repository.


---

## 🎯 Current Scope (v1)

- README-only ingestion
- Vector similarity retrieval
- Strict grounded answers

---

## 🛠 Planned Improvements

- Hybrid retrieval (keyword + vector)
- Code-aware chunking
- Metadata filtering
- Query rewriting
- Multi-file repository support

---

## 📌 Why This Project?

This project was built to deeply understand RAG architecture by implementing:

- Manual chunking strategy
- Embedding pipeline
- FAISS indexing
- Retrieval debugging
- Hallucination mitigation

Rather than relying entirely on frameworks.

---

## ⚠️ Notes

- The `data/` directory is generated at runtime and excluded from version control.
- `.env` is not tracked for security reasons.

---

## 🧑‍💻 Author

Manoj – Computer Science Student  
Focused on backend systems and AI-powered retrieval applications.
