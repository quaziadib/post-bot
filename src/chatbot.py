"""
Chatbot Module for RAG System

This module provides the chatbot interface that uses OpenAI's chat models
combined with the RAG retrieval system to provide informed responses.
"""

import os
from typing import List, Dict, Any, Optional
from openai import OpenAI
import logging
try:
    from .retrieval import RAGRetriever
except ImportError:
    # Fallback for when running as script
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).parent))
    from retrieval import RAGRetriever

logger = logging.getLogger(__name__)


class RAGChatbot:
    """Chatbot that uses RAG for informed responses about Bangladesh Post Office documents."""

    def __init__(self, retriever: RAGRetriever, api_key: str = None,
                 model: str = "gpt-3.5-turbo", temperature: float = 0.1):
        """
        Initialize the RAG chatbot.

        Args:
            retriever: RAG retrieval system
            api_key: OpenAI API key (if None, uses environment variable)
            model: OpenAI chat model to use
            temperature: Temperature for response generation
        """
        self.retriever = retriever
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key must be provided or set in OPENAI_API_KEY environment variable")

        self.model = model
        self.temperature = temperature
        self.client = OpenAI(api_key=self.api_key)

        # System prompt for the chatbot
        self.system_prompt = """
You are a helpful assistant specializing in Bangladesh Post Office information.
You have access to official Bangladesh Post Office manuals and documents through a retrieval system.

Your role is to:
1. Answer questions about Bangladesh Post Office rules, procedures, and services
2. Provide accurate information based on the retrieved documents
3. Be helpful, professional, and clear in your responses
4. If information is not available in the provided context, say so clearly
5. Always cite the source and page number when providing information
6. Keep responses concise but informative

When responding:
- Use the provided context to answer questions
- If the context doesn't contain relevant information, state that clearly
- Be polite and professional
- Structure your answers clearly
"""

        logger.info(f"Initialized RAG chatbot with model: {model}")

    def chat(self, user_message: str, conversation_history: Optional[List[Dict[str, str]]] = None) -> str:
        """
        Generate a response to a user message using RAG.

        Args:
            user_message: User's question or message
            conversation_history: Previous conversation turns (optional)

        Returns:
            Chatbot response
        """
        try:
            # Get relevant context from documents
            context = self.retriever.get_relevant_context(
                query=user_message,
                max_context_length=3000,  # Leave room for conversation
                top_k=5
            )

            # Build messages for OpenAI API
            messages = [{"role": "system", "content": self.system_prompt}]

            # Add conversation history if provided
            if conversation_history:
                messages.extend(conversation_history[-6:])  # Keep last 6 messages for context

            # Add current user message with context
            user_prompt = f"""
Based on the following information from Bangladesh Post Office documents:

{context}

Please answer this question: {user_message}

If the provided information doesn't contain the answer, please say so clearly.
"""

            messages.append({"role": "user", "content": user_prompt})

            # Generate response
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=self.temperature,
                max_tokens=1000,
                top_p=1.0,
                frequency_penalty=0.0,
                presence_penalty=0.0
            )

            bot_response = response.choices[0].message.content.strip()

            logger.info(f"Generated response for query: {user_message[:50]}...")
            return bot_response

        except Exception as e:
            logger.error(f"Failed to generate chat response: {e}")
            return "I apologize, but I encountered an error while processing your question. Please try again."

    def get_chat_info(self) -> Dict[str, Any]:
        """Get information about the chatbot configuration."""
        return {
            "model": self.model,
            "temperature": self.temperature,
            "system_prompt_length": len(self.system_prompt),
            "retrieval_system": self.retriever.get_retrieval_stats()
        }


class ChatSession:
    """Manages a chat session with conversation history."""

    def __init__(self, chatbot: RAGChatbot):
        """
        Initialize a chat session.

        Args:
            chatbot: RAG chatbot instance
        """
        self.chatbot = chatbot
        self.conversation_history: List[Dict[str, str]] = []

    def send_message(self, message: str) -> str:
        """
        Send a message and get a response, maintaining conversation history.

        Args:
            message: User message

        Returns:
            Chatbot response
        """
        # Add user message to history
        self.conversation_history.append({"role": "user", "content": message})

        # Get response
        response = self.chatbot.chat(message, self.conversation_history)

        # Add bot response to history
        self.conversation_history.append({"role": "assistant", "content": response})

        return response

    def clear_history(self):
        """Clear the conversation history."""
        self.conversation_history = []
        logger.info("Cleared conversation history")

    def get_history(self) -> List[Dict[str, str]]:
        """Get the conversation history."""
        return self.conversation_history.copy()

    def get_history_summary(self) -> str:
        """Get a summary of the conversation history."""
        if not self.conversation_history:
            return "No conversation history."

        total_messages = len(self.conversation_history)
        user_messages = len([msg for msg in self.conversation_history if msg["role"] == "user"])

        return f"Conversation has {total_messages} messages ({user_messages} from user, {total_messages - user_messages} from assistant)."