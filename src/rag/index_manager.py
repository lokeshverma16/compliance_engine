import os
from langchain_openai import AzureOpenAIEmbeddings
from langchain_community.vectorstores.azuresearch import AzureSearch
import src.config  # ensures env vars are loaded

def get_embeddings() -> AzureOpenAIEmbeddings:
    """Initialize and return Azure OpenAI Embeddings."""
    return AzureOpenAIEmbeddings(
        azure_deployment=os.environ.get("AZURE_OPENAI_EMBEDDING_DEPLOYMENT", "text-embedding-3-large"),
        openai_api_version=os.environ.get("AZURE_OPENAI_API_VERSION", "2023-05-15"),
    )

def get_vector_store() -> AzureSearch:
    """Initialize and return the Azure AI Search Vector Store."""
    embeddings = get_embeddings()
    index_name = os.environ.get("AZURE_SEARCH_INDEX_NAME", "compliance-policies-index")
    
    return AzureSearch(
        azure_search_endpoint=os.environ.get("AZURE_SEARCH_ENDPOINT"),
        azure_search_key=os.environ.get("AZURE_SEARCH_KEY"),
        index_name=index_name,
        embedding_function=embeddings.embed_query,
    )

def ensure_index_exists():
    """Validates the connection / creates the index schema if it doesn't exist."""
    print("Verifying Azure AI Search connection and index...")
    # AzureSearch initialization automatically attempts to create the index if missing
    store = get_vector_store()
    print(f"Vector Store initialized connected to index: {store.index_name}")
    return store
