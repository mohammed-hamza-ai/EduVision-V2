from app.infrastructure.embeddings.embedding_gateway import (
    EmbeddingGateway,
)
from app.infrastructure.vector_db.vector_store import (
    VectorStore,
)

embedding_gateway = (
    EmbeddingGateway()
)

vector_store = (
    VectorStore()
)