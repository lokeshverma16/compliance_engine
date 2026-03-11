from src.rag.index_manager import get_vector_store

def retrieve_policies(query: str, k: int = 3) -> str:
    """
    Grabs the top `k` relevant policies from Azure AI Search based on the transcript/OCR.
    """
    try:
        vector_store = get_vector_store()
        # Perform similarity search
        docs = vector_store.similarity_search(query, k=k)
        
        # Concat the page content so the LLM can parse it in the prompt
        if not docs:
            return "No specific regulatory policies found matching the context."
            
        policies_text = "\n\n".join([f"Policy {i+1}:\n{doc.page_content}" for i, doc in enumerate(docs)])
        return policies_text
        
    except Exception as e:
        print(f"Search failed: {e}")
        # In prod, we'd probably fail harder here or use a strict fallback
        return f"Error connecting to Vector Store: {str(e)}"
