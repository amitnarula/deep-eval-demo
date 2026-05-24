from openai import OpenAI
from typing import Optional, List
from backend.app.core.config import settings


class LLMService:
    """Service for interacting with OpenAI APIs."""
    
    def __init__(self):
        self.client = OpenAI(api_key='<apikey>')
        self.model = settings.openai_model
    
    def generate_response(
        self,
        prompt: str,
        system_message: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: int = 1000,
    ) -> str:
        """Generate a response using OpenAI GPT model."""
        messages = []
        
        if system_message:
            messages.append({
                "role": "system",
                "content": system_message
            })
        
        messages.append({
            "role": "user",
            "content": prompt
        })
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens,
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error generating response: {str(e)}"
    
    def generate_response_with_history(
        self,
        messages: List[dict],
        system_message: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: int = 1000,
    ) -> str:
        """Generate a response with full conversation history."""
        chat_messages = []
        
        if system_message:
            chat_messages.append({
                "role": "system",
                "content": system_message
            })
        
        chat_messages.extend(messages)
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=chat_messages,
                temperature=temperature,
                max_tokens=max_tokens,
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error generating response: {str(e)}"


# Global instance
llm_service = LLMService()
