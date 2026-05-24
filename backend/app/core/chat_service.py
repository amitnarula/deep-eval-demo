from typing import List, Dict, Optional
from backend.app.core.llm_service import llm_service
from backend.app.rag.retrieval import rag_retrieval
from backend.app.agents.banking_agent import banking_agent
from backend.app.core.config import settings
from datetime import datetime


class ChatService:
    """Service for managing chat interactions with RAG and agents."""
    
    def __init__(self):
        self.conversations: Dict[str, List[Dict]] = {}
    
    def create_conversation(self, conversation_id: str) -> Dict:
        """Create a new conversation."""
        if conversation_id not in self.conversations:
            self.conversations[conversation_id] = []
        return {
            "id": conversation_id,
            "created_at": datetime.now().isoformat(),
            "messages": []
        }
    
    def get_conversation(self, conversation_id: str) -> Optional[List[Dict]]:
        """Get conversation history."""
        return self.conversations.get(conversation_id)
    
    def process_query(
        self,
        user_message: str,
        conversation_id: str,
        use_rag: bool = None,
    ) -> Dict:
        """
        Process user query with RAG and banking agent.
        
        Returns:
            Dict with response, sources, intent, and metadata
        """
        if use_rag is None:
            use_rag = settings.rag_enabled
        
        # Initialize conversation if needed
        if conversation_id not in self.conversations:
            self.create_conversation(conversation_id)
        
        # Add user message to history
        self.conversations[conversation_id].append({
            "role": "user",
            "content": user_message,
            "timestamp": datetime.now().isoformat()
        })
        
        # Detect intent
        intent = banking_agent.detect_intent(user_message)
        system_prompt = banking_agent.get_system_prompt(intent)
        
        # Build prompt with RAG context
        prompt = user_message
        sources = []
        
        if use_rag:
            context = rag_retrieval.get_context(user_message)
            if context:
                prompt = f"{context}\n\nUser Question: {user_message}"
                # Extract sources
                results = rag_retrieval.retrieve(user_message)
                sources = [
                    {
                        "document": source,
                        "relevance": float(score),
                        "preview": doc[:200]
                    }
                    for doc, score, source in results
                ]
        
        # Prepare conversation history for context (last 5 messages)
        history_messages = []
        recent_messages = self.conversations[conversation_id][:-1]  # Exclude the current message
        for msg in recent_messages[-5:]:
            history_messages.append({
                "role": msg["role"],
                "content": msg["content"]
            })
        
        # Generate response using LLM
        if history_messages:
            response_text = llm_service.generate_response_with_history(
                history_messages + [{"role": "user", "content": prompt}],
                system_message=system_prompt,
                temperature=0.7,
                max_tokens=500
            )
        else:
            response_text = llm_service.generate_response(
                prompt,
                system_message=system_prompt,
                temperature=0.7,
                max_tokens=500
            )
        
        # Add assistant response to history
        self.conversations[conversation_id].append({
            "role": "assistant",
            "content": response_text,
            "timestamp": datetime.now().isoformat()
        })
        
        # Format response
        result = {
            "response": response_text,
            "intent": intent.value,
            "sources": sources,
            "rag_used": use_rag and len(sources) > 0,
            "conversation_id": conversation_id,
            "timestamp": datetime.now().isoformat()
        }
        
        return result
    
    def clear_conversation(self, conversation_id: str) -> bool:
        """Clear conversation history."""
        if conversation_id in self.conversations:
            self.conversations[conversation_id] = []
            return True
        return False


# Global instance
chat_service = ChatService()
