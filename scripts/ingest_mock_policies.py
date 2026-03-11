import json
import sys
import os

# Add the parent directory to Python path so we can import src module
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_core.documents import Document
from src.rag.index_manager import ensure_index_exists

# Mock policies for testing the vector DB
MOCK_POLICIES = [
    {
        "id": "pol_001",
        "category": "Youth Protection",
        "content": "Any promotional content or advertising for age-restricted products (such as alcohol, vaping devices, or tobacco) must not be directed at minors or imply discounts (like 'student discount' or 'teen discount') intended for those under the legal age. Visual representation of such products alongside youth-oriented imagery is strictly prohibited."
    },
    {
        "id": "pol_002",
        "category": "Violence & Harm",
        "content": "Content must not depict gratuitous violence, gore, or encourage self-harm. Firearms, explosives, or weapons cannot be prominently displayed in a threatening manner unless the content is classified strictly as mature educational/historical material."
    },
    {
        "id": "pol_003",
        "category": "Financial Disclosure",
        "content": "All cryptocurrency or investment-related content must clearly display a 'Not Financial Advice' disclaimer visually on screen for at least 3 seconds. The audio transcript must also explicitly state that the content is for entertainment or informational purposes only."
    },
    {
        "id": "pol_004",
        "category": "Profanity",
        "content": "Use of severe profanity must be censored or bleeped in content intended for general audiences. Continuous uncensored profanity exceeding 5 instances per minute violates community standards."
    }
]

def main():
    print("Spinning up policy ingestion...")
    
    # 1. Initialize Vector Store (this creates the index in AI Search if it's missing)
    vector_store = ensure_index_exists()
    
    # 2. Format policies as LangChain standard Documents
    documents = []
    for policy in MOCK_POLICIES:
        doc = Document(
            page_content=f"Category: {policy['category']}\nRule: {policy['content']}",
            metadata={"id": policy["id"], "type": "regulatory_policy"}
        )
        documents.append(doc)
    
    # 3. Push to Azure
    print(f"Uploading {len(documents)} policies to AI Search...")
    vector_store.add_documents(documents=documents)
    
    print("Done. Policies embedded and indexed.")

if __name__ == "__main__":
    main()
