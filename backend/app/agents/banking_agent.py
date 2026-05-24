import re
from typing import Dict, Tuple
from enum import Enum


class BankingIntent(str, Enum):
    """Banking agent intents."""
    ACCOUNT_BALANCE = "account_balance"
    TRANSACTION_HISTORY = "transaction_history"
    TRANSFER = "transfer"
    ACCOUNT_TYPES = "account_types"
    SECURITY = "security"
    FEES = "fees"
    SUPPORT = "support"
    GENERAL = "general"


class BankingAgent:
    """Banking agent with intent routing and domain-specific handling."""
    
    def __init__(self):
        self.intent_keywords = {
            BankingIntent.ACCOUNT_BALANCE: [
                "balance", "how much", "account balance", "funds",
                "what do i have", "available funds", "current balance"
            ],
            BankingIntent.TRANSACTION_HISTORY: [
                "transaction", "history", "past transactions", "recent transactions",
                "transfer history", "payment history", "statement"
            ],
            BankingIntent.TRANSFER: [
                "transfer", "send money", "wire", "pay", "send funds",
                "moving money", "payment"
            ],
            BankingIntent.ACCOUNT_TYPES: [
                "account type", "what account", "account features", "savings",
                "checking", "account options", "which account"
            ],
            BankingIntent.SECURITY: [
                "security", "fraud", "safe", "protection", "hack",
                "password", "security question", "verification"
            ],
            BankingIntent.FEES: [
                "fee", "cost", "charge", "expensive", "how much does",
                "pricing", "overdraft"
            ],
            BankingIntent.SUPPORT: [
                "help", "support", "contact", "customer service",
                "phone number", "hours", "live chat"
            ],
        }
    
    def detect_intent(self, user_message: str) -> BankingIntent:
        """Detect user intent from message."""
        message_lower = user_message.lower()
        
        # Score each intent
        scores = {}
        for intent, keywords in self.intent_keywords.items():
            score = sum(1 for keyword in keywords if keyword in message_lower)
            scores[intent] = score
        
        # Return intent with highest score
        if max(scores.values()) > 0:
            return max(scores, key=scores.get)
        
        return BankingIntent.GENERAL
    
    def get_system_prompt(self, intent: BankingIntent) -> str:
        """Get specialized system prompt based on intent."""
        base_prompt = "You are a helpful banking customer service agent. Be professional, concise, and helpful."
        
        intent_prompts = {
            BankingIntent.ACCOUNT_BALANCE: 
                base_prompt + " Focus on providing account balance information clearly. " +
                "Always mention the account type if relevant.",
            
            BankingIntent.TRANSACTION_HISTORY:
                base_prompt + " Provide transaction history in a clear, chronological format. " +
                "Include transaction dates, amounts, and descriptions.",
            
            BankingIntent.TRANSFER:
                base_prompt + " When discussing transfers, emphasize security and verification steps. " +
                "Always mention fees that may apply.",
            
            BankingIntent.ACCOUNT_TYPES:
                base_prompt + " Compare account types based on features, fees, and benefits. " +
                "Help the user choose the right account for their needs.",
            
            BankingIntent.SECURITY:
                base_prompt + " Take security concerns seriously and provide clear guidance. " +
                "Always recommend contacting support for suspicious activity.",
            
            BankingIntent.FEES:
                base_prompt + " Provide transparent fee information. Break down different fee types. " +
                "Suggest ways to minimize fees.",
            
            BankingIntent.SUPPORT:
                base_prompt + " Provide customer support information clearly. " +
                "Offer multiple contact options when possible.",
            
            BankingIntent.GENERAL:
                base_prompt
        }
        
        return intent_prompts.get(intent, base_prompt)
    
    def format_response(self, response: str, intent: BankingIntent) -> Dict:
        """Format the response with metadata."""
        return {
            "response": response,
            "intent": intent.value,
            "has_disclaimer": intent in [
                BankingIntent.SECURITY,
                BankingIntent.TRANSFER,
                BankingIntent.FEES
            ]
        }


# Global instance
banking_agent = BankingAgent()
