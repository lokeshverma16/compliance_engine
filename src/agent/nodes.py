import os
from typing import List
from pydantic import BaseModel, Field

from langchain_openai import AzureChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from src.agent.state import GraphState
from src.rag.retriever import retrieve_policies

# Initialize Azure OpenAI instance for grounded reasoning
llm = AzureChatOpenAI(
    azure_deployment=os.environ.get("AZURE_OPENAI_DEPLOYMENT", "gpt-4o"),
    api_version=os.environ.get("AZURE_OPENAI_API_VERSION", "2024-02-15-preview"),
    temperature=0.0  # Crucial: 0 temperature ensures deterministic behavior for compliance auditing
)

def retrieve_rules_node(state: GraphState) -> dict:
    """
    Agent 1 (Retriever): Queries Azure AI Search to fetch regulatory policies based on video context.
    """
    search_query = f"Transcript Content: {state['transcript']} \nVisual Context (OCR): {state['ocr_text']}"
    policies = retrieve_policies(search_query)
    
    # We return the dictionary keys we want to update the state with
    return {"retrieved_policies": policies}

def audit_node(state: GraphState) -> dict:
    """
    Agent 2 (Auditor): Uses LLM to compare combined multi-modal video context against retrieved rules.
    """
    # Force the LLM to ground its reasoning solely on the retrieved rules
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are an expert strict compliance auditor. Review the multi-modal evidence (video transcript and OCR) against the provided official regulatory policies. Determine if there is a policy violation. Base your decision ONLY on the provided policies."),
        ("human", "Policies to enforce:\n{policies}\n\nEvidence Transcript:\n{transcript}\n\nEvidence OCR:\n{ocr_text}\n\nAnalyze for violations and explain your detailed reasoning step-by-step.")
    ])
    
    chain = prompt | llm
    
    response = chain.invoke({
        "policies": state["retrieved_policies"],
        "transcript": state["transcript"],
        "ocr_text": state["ocr_text"]
    })
    
    return {"compliance_decision": response.content}

# Create a strict Pydantic Model to guarantee structured reporting output
class ComplianceReport(BaseModel):
    is_compliant: bool = Field(description="True if completely compliant, False if any policies are violated")
    violated_policies: List[str] = Field(description="List of specific policy categories/rules violated. Empty if compliant.")
    reasoning: str = Field(description="Detailed explanation justifying the decision based on grounded retrieved context.")

def reporter_node(state: GraphState) -> dict:
    """
    Agent 3 (Reporter): Generates a structured, determinisitic JSON-like report from the auditing raw thought process.
    """
    # .with_structured_output forces the LLM to output a precise JSON schema
    structured_llm = llm.with_structured_output(ComplianceReport)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a formatter. Your job is to extract a strictly structured compliance report from the raw audit reasoning provided."),
        ("human", "Raw Audit Reasoning:\n{reasoning}\n\nGenerate the structured compliance report json.")
    ])
    
    chain = prompt | structured_llm
    
    # Pydantic BaseModel instance is returned
    report = chain.invoke({"reasoning": state["compliance_decision"]})
    
    return {"final_report": report.model_dump()}
