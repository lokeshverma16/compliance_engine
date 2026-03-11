from typing import TypedDict, Any

class GraphState(TypedDict):
    """
    Represents the state of our multi-agent LangGraph workflow.
    State is passed seamlessly between nodes allowing observability and determinism.
    """
    video_id: str
    transcript: str      # Extracted audio text
    ocr_text: str        # Extracted visual text
    retrieved_policies: str   # Rag context
    compliance_decision: str  # Raw LLM reasoning
    final_report: dict[str, Any]   # Structured Final Output
