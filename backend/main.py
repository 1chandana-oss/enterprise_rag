
import os
import sys
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, UploadFile, File
import shutil

from schemas import (
    QuestionRequest,
    QuestionResponse,
    Source,
)

import pickle

sys.path.append(os.path.abspath("../src"))
from research_assistant import ResearchAssistant
from parser import extract_text
from cleaner import clean_text
from chunker import create_chunks
from embedder import Embedder
from vector_store import VectorStore

chunk_path = "../data/chunks.pkl"

with open(chunk_path, "rb") as f:
    chunks = pickle.load(f)

assistant = ResearchAssistant(chunks)
embedder = Embedder()
store = VectorStore()

app = FastAPI(
    title="Enterprise RAG API",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "Enterprise RAG API is running!"
    }

@app.post("/ask", response_model=QuestionResponse)
def ask(request: QuestionRequest):

    answer, results = assistant.ask(request.question)

    sources = []

    for result in results:
        sources.append(
            Source(
                chunk_id=result.chunk_id,
                text=result.text
            )
        )

    status = "success"

    if "Gemini API" in answer:
        status = "llm_unavailable"

    return QuestionResponse(
        answer=answer,
        status=status,
        sources=sources
    )

@app.post("/upload")
def upload_pdf(file: UploadFile = File(...)):

    # Save uploaded PDF
    save_path = f"../data/{file.filename}"

    with open(save_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Parse PDF
    text = extract_text(save_path)

    # Clean text
    text = clean_text(text)

    # Chunk text
    chunks = create_chunks(text)

    # Generate embeddings
    embeddings = embedder.encode(chunks)

    # Create collection if needed
    store.create_collection("research_papers")

    # Upload vectors
    store.upload_embeddings(
        collection_name="research_papers",
        embeddings=embeddings,
        chunks=chunks,
    )

    return {
        "message": "PDF uploaded successfully!",
        "chunks": len(chunks),
    }