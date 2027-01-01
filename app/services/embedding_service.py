from langchain.embeddings import OpenAIEmbeddings

from app.configs import settings
from functools import lru_cache

@lru_cache() # creating a cache for the embeddings model to avoid reloading it multiple times
def get_embeddings()-> OpenAIEmbeddings:
    """Get the embeddings model."""
    return OpenAIEmbeddings(
        model=settings.embedding_model_name,
        openai_api_key=settings.openai_api_key)
    