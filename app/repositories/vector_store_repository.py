
from functools import lru_cache
import uuid
from qdrant_client.http.exceptions import UnexpectedResponse
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from app.configs.settings import get_settings
from app.services.embedding_service import get_embeddings
from app.utils.logger import get_logger
from langchain_core.documents import Document
from qdrant_client.http.models import Distance, VectorParams

DISTANCE=1536
logger = get_logger(__name__)

@lru_cache() # creating a cache for the Qdrant client to avoid reloading it multiple times
def get_qdrant_client()-> QdrantClient:
    """Get the Qdrant client."""
    return QdrantClient(url=get_settings().qdrant_url)

class VectorStoreRepository: #This class centralizes Qdrant operations.
    
    def __init__(self, collection_name: str | None=None):
        settings = get_settings()
        self.collection_name = collection_name or settings.collection_name
        self.client = get_qdrant_client()
        self._vector_store:QdrantVectorStore | None = None
        
    @property
    def vector_store(self)-> QdrantVectorStore: #QdrantVectorStore = how your Python code interacts with those vectors
        """Get the vector store.""" 
        if self._vector_store is None:
            self._vector_store = QdrantVectorStore(
                client=self.client,
                collection_name=self.collection_name,
                embedding=get_embeddings()
            )
        return self._vector_store
    
    def ensure_collection_exists(self)-> None: #Qdrant collection = where the vectors are stored
        """Ensure the collection exists in Qdrant."""
        try:
            self.client.get_collection(self.collection_name)
        except UnexpectedResponse as exc:
            if exc.status_code != 404:
                raise
            logger.info(
                "Collection '%s' does not exist. Creating it...",
                self.collection_name,
            )
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(
                    size=get_embeddings().embedding_dimension or 1536,
                    distance=Distance.COSINE,
                ),
            )
    def add_documents(self, documents: list[Document]) -> list[str]:
        """Add documents to the vector store."""
        
        if not documents:
            return []
        ids = [str(uuid.uuid4()) for _ in documents]
        self.vector_store.add_documents(documents,ids=ids)
        return ids
    
    def delete_collection(self)-> None:
        """Delete the collection from Qdrant."""
        self.client.delete_collection(self.collection_name)
    
    def search_with_score(self, query: str, top_k: int) -> list[tuple[Document, float]]:
        """Search the vector store with a query and return documents with their scores."""
        settings = get_settings()
        k = top_k or settings.retriever_top_k
        return self.vector_store.similarity_search_with_score(query, k=k)
    
    def search(self, query:str, top_k:int)->list[Document]:
        """Search the vector store with a query and return documents."""
        settings = get_settings()
        k = top_k or settings.retriever_top_k
        return self.vector_store.similarity_search(query, k=k)
    
    def health_check(self)-> bool:
        """Check the health of the vector store."""
        try:
            self.client.get_collection(self.collection_name)
            return True
        except UnexpectedResponse as exc:
            if exc.status_code == 404:
                return False
            raise
