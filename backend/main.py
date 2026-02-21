from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from services.rag_service import RAGService
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

rag_service = RAGService()

class RepoRequest(BaseModel):
    repo_url: str

class QuestionRequest(BaseModel):
    question: str

@app.get("/")
def root():
    return {"message": "Welcome to the GitHub RAG API"}

@app.post("/load_repo")
def load_repo(data: RepoRequest):
    try:
        rag_service.load_repo(data.repo_url)
        return {"message": f"Repository {data.repo_url} loaded successfully"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/ask")
def ask_question(request: QuestionRequest):
    try:
        answer = rag_service.ask(request.question)
        return {"answer": answer}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))