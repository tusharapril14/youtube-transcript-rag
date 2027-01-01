from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache
# Config class 

class Settings(BaseSettings):
    """env settings class for the application."""
    
    model_config = SettingsConfigDict(
        env_file = ".env",
        env_file_encoding = "utf-8",
        case_sensitive = False
    )
    
    #OPENAI
    openai_api_key: str = ""
    
    #Qdrant
    qdrant_url: str = ""
    
    #Temporal
    temporal_host: str = ""
    temporal_namespace: str = ""
    temporal_task_queue: str = ""
    
    #Collections and model  
    collection_name: str = ""
    embedding_model_name: str = Field("", validation_alias="EMBEDDING_MODEL")
    llm_model_name: str = Field("", validation_alias="LLM_MODEL")
    llm_model_temperature: float = Field(0.0, validation_alias="LLM_TEMPERATURE")
    chunk_size: int = 1000
    chunk_overlap: int = 200
    retriever_top_k: int = Field(4, validation_alias="RETRIEVAL_K")
    
    
    #API
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    log_level: str = "INFO"
    app_name: str = "Youtube Transcript RAG"
    
    
    #Uploads
    max_files_per_upload: int = 10
    index_batch_size: int = 100
    
    #Ingestion mode
    use_temporal_ingestion: bool = False
    enable_ragas_evaluation: bool = False

@lru_cache()  # creating a cache for the settings to avoid reloading it multiple times
def get_settings()-> Settings:
    """Get the application settings."""
    return Settings()
