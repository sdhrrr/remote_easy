# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
from rag_handler import RAGHandler

# Initialize FastAPI app
app = FastAPI()

# CORS middleware to allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Adjust for your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize RAG Handler
# This will load the document, create embeddings, and set up the QA chain.
# It's done once on startup for efficiency.
rag_handler = RAGHandler(document_path="../rag_text.txt")

class Query(BaseModel):
    text: str

@app.post("/ask")
async def ask_question(query: Query):
    """
    Endpoint to ask a question about the meeting transcription.
    """
    answer = rag_handler.ask_question(query.text)
    return {"answer": answer}

@app.get("/generate-notes")
async def generate_notes():
    """
    Endpoint to generate a summary of the meeting notes.
    """
    notes = rag_handler.generate_notes()
    return {"notes": notes}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
