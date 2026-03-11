from src.rag.index_manager import get_vector_store

def retrieve_policies(query: str, k: int = 3) -> str:
    """
    Retrieves the top `k` relevant policies from Azure AI Search
    based on the input query context.
    
    Args:
        query (str): The search phrase combining transcript/OCR data.
        k (int): The number of relevant documents to return.
        
    Returns:
        str: A concatenated string of the retrieved policy texts.
    """
    try:
        vector_store = get_vector_store()
        # Perform similarity search
        docs = vector_store.similarity_search(query, k=k)
        
        # We concatenate the page context so it can be fed into the LLM prompt later
        if not docs:
            return "No specific regulatory policies found matching the context."
            
        policies_text = "\n\n".join([f"Policy {i+1}:\n{doc.page_content}" for i, doc in enumerate(docs)])
        return policies_text
        
    except Exception as e:
        print(f"Error retrieving policies: {e}")
        # In a real system, you might want to fail explicitly or return a default fallback
        return f"Error connecting to Vector Store: {str(e)}"
