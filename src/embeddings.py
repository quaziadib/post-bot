"""
Embeddings Module for RAG System

This module provides document embedding functionality using OpenAI's
embedding models for converting text into vector representations.
"""

import os
from typing import List, Dict, Any
from openai import OpenAI
import logging
import time
from tenacity import retry, stop_after_attempt, wait_exponential

logger = logging.getLogger(__name__)


class EmbeddingService:
    """Service for generating embeddings using OpenAI API."""

    def __init__(self, api_key: str = None, model: str = "text-embedding-3-small"):
        """
        Initialize the embedding service.

        Args:
            api_key: OpenAI API key (if None, uses environment variable)
            model: OpenAI embedding model to use
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key must be provided or set in OPENAI_API_KEY environment variable")

        self.model = model
        self.client = OpenAI(api_key=self.api_key)

        # Model dimensions for different embedding models
        self.model_dimensions = {
            "text-embedding-3-small": 1536,
            "text-embedding-3-large": 3072,
            "text-embedding-ada-002": 1536
        }

        self.dimension = self.model_dimensions.get(model, 1536)
        logger.info(f"Initialized embedding service with model: {model} (dimension: {self.dimension})")

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=4, max=10))
    def get_embeddings(self, texts: List[str], batch_size: int = 100) -> List[List[float]]:
        """
        Generate embeddings for a list of texts.

        Args:
            texts: List of text strings to embed
            batch_size: Number of texts to process in each API call

        Returns:
            List of embedding vectors
        """
        if not texts:
            return []

        all_embeddings = []

        try:
            # Process texts in batches to avoid API limits
            for i in range(0, len(texts), batch_size):
                batch_texts = texts[i:i + batch_size]
                logger.info(f"Processing batch {i//batch_size + 1}/{(len(texts) + batch_size - 1)//batch_size}")

                # Clean and prepare texts
                cleaned_texts = [self._clean_text(text) for text in batch_texts]

                # Make API call
                response = self.client.embeddings.create(
                    input=cleaned_texts,
                    model=self.model
                )

                # Extract embeddings
                batch_embeddings = [data.embedding for data in response.data]
                all_embeddings.extend(batch_embeddings)

                # Rate limiting - avoid hitting API limits
                if i + batch_size < len(texts):
                    time.sleep(0.1)  # Small delay between batches

            logger.info(f"Generated embeddings for {len(texts)} texts")
            return all_embeddings

        except Exception as e:
            logger.error(f"Failed to generate embeddings: {e}")
            raise

    def get_embedding(self, text: str) -> List[float]:
        """
        Generate embedding for a single text.

        Args:
            text: Text string to embed

        Returns:
            Embedding vector
        """
        embeddings = self.get_embeddings([text])
        return embeddings[0] if embeddings else []

    def _clean_text(self, text: str) -> str:
        """
        Clean and prepare text for embedding.

        Args:
            text: Raw text

        Returns:
            Cleaned text
        """
        if not text:
            return ""

        # Remove excessive whitespace
        text = " ".join(text.split())

        # Truncate if too long (OpenAI has token limits)
        # Rough estimate: 1 token ≈ 4 characters for English text
        max_chars = 8000  # Conservative limit
        if len(text) > max_chars:
            text = text[:max_chars]
            logger.warning(f"Text truncated to {max_chars} characters for embedding")

        return text

    def get_model_info(self) -> Dict[str, Any]:
        """Get information about the current embedding model."""
        return {
            "model": self.model,
            "dimension": self.dimension,
            "provider": "OpenAI"
        }

    def estimate_tokens(self, text: str) -> int:
        """
        Estimate the number of tokens in a text string.
        Rough approximation: 1 token ≈ 4 characters for English text.

        Args:
            text: Text to estimate tokens for

        Returns:
            Estimated token count
        """
        return len(text) // 4

    def estimate_cost(self, texts: List[str]) -> float:
        """
        Estimate the cost of generating embeddings for texts.
        Based on OpenAI pricing as of 2024.

        Args:
            texts: List of texts to estimate cost for

        Returns:
            Estimated cost in USD
        """
        # Pricing per 1K tokens (approximate)
        pricing = {
            "text-embedding-3-small": 0.00002,
            "text-embedding-3-large": 0.00013,
            "text-embedding-ada-002": 0.0001
        }

        rate = pricing.get(self.model, 0.00002)
        total_tokens = sum(self.estimate_tokens(text) for text in texts)
        total_cost = (total_tokens / 1000) * rate

        return total_cost