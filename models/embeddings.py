# models/embeddings.py
import os
import sys
from typing import Optional

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from langchain_openai import OpenAIEmbeddings
from langchain_google_genai import GoogleGenerativeAIEmbeddings

from config.config import settings


def get_embedding_model(provider: Optional[str] = "openai"):
    """
    Return an embedding model instance for RAG.

    Defaults to OpenAI embeddings. Can be switched to Gemini if needed.
    """
    if provider is None:
        provider = "openai"

    provider = provider.lower()

    if provider == "openai":
        if not settings.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is required for OpenAI embeddings.")
        # Uses OpenAI's default text embedding model
        return OpenAIEmbeddings(api_key=settings.OPENAI_API_KEY)

    if provider in ("gemini", "google"):
        if not settings.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY / GOOGLE_API_KEY is required for Gemini embeddings.")
        # Example model name; can be adjusted to a valid embedding model
        return GoogleGenerativeAIEmbeddings(
            model="text-embedding-004",
            google_api_key=settings.GEMINI_API_KEY,
        )

    raise ValueError("Unsupported embedding provider: {}".format(provider))
