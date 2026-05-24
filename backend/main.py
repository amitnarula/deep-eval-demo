import os
from backend.eval_api import router as eval_router
import sys
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
import uuid

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from backend.app.core.config import settings
from backend.app.core.chat_service import chat_service
from backend.app.rag.retrieval import rag_retrieval


# Request/Response models
class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None
    use_rag: Optional[bool] = None


class ChatResponse(BaseModel):
    response: str
    intent: str
    sources: List[dict]
    rag_used: bool
    conversation_id: str
    timestamp: str


class ConversationResponse(BaseModel):
    id: str
    created_at: str
    messages: List[dict]


class DocumentResponse(BaseModel):
    source: str
    content_preview: str
    word_count: int


# Initialize FastAPI app

app = FastAPI(
    title="Banking RAG Agent",
    description="A RAG-based banking agent using OpenAI APIs",
    version="1.0.0"
)

# Mount DeepEval router for evaluation endpoint
app.include_router(eval_router)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_url, "http://localhost:*", "http://127.0.0.1:*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "model": settings.openai_model,
        "rag_enabled": settings.rag_enabled,
        "documents_loaded": len(rag_retrieval.get_document_list())
    }


# Chat endpoint
@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Main chat endpoint. Processes user query with RAG and returns response.
    
    - **message**: User message
    - **conversation_id**: Optional conversation ID (generated if not provided)
    - **use_rag**: Optional flag to enable/disable RAG (default from settings)
    """
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")
    
    conversation_id = request.conversation_id or str(uuid.uuid4())
    
    try:
        result = chat_service.process_query(
            request.message,
            conversation_id,
            request.use_rag
        )
        return ChatResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Chat error: {str(e)}")


# Conversation endpoints
@app.post("/api/conversations", response_model=ConversationResponse)
async def create_conversation():
    """Create a new conversation."""
    conversation_id = str(uuid.uuid4())
    conv = chat_service.create_conversation(conversation_id)
    return ConversationResponse(
        id=conv["id"],
        created_at=conv["created_at"],
        messages=[]
    )


@app.get("/api/conversations/{conversation_id}", response_model=ConversationResponse)
async def get_conversation(conversation_id: str):
    """Get conversation history."""
    messages = chat_service.get_conversation(conversation_id)
    if messages is None:
        raise HTTPException(status_code=404, detail="Conversation not found")
    return ConversationResponse(
        id=conversation_id,
        created_at="",
        messages=messages
    )


@app.delete("/api/conversations/{conversation_id}")
async def clear_conversation(conversation_id: str):
    """Clear conversation history."""
    if chat_service.clear_conversation(conversation_id):
        return {"status": "cleared"}
    raise HTTPException(status_code=404, detail="Conversation not found")


# Documents endpoint
@app.get("/api/documents", response_model=List[DocumentResponse])
async def get_documents():
    """Get list of loaded documents."""
    docs = rag_retrieval.get_document_list()
    return [DocumentResponse(**doc) for doc in docs]


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "backend.main:app",
        host=settings.server_host,
        port=settings.server_port,
        reload=settings.debug,
    )
