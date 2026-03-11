from langgraph.graph import StateGraph, END
from src.agent.state import GraphState
from src.agent.nodes import retrieve_rules_node, audit_node, reporter_node

def build_compliance_workflow():
    """
    Constructs and compiles the Multi-Modal Compliance Orchestration Graph.
    This defines the execution topology and telemetry bounds for LangSmith.
    """
    workflow = StateGraph(GraphState)
    
    # 1. Add all the computational nodes (Agents)
    workflow.add_node("RetrievalAgent", retrieve_rules_node)
    workflow.add_node("AuditorAgent", audit_node)
    workflow.add_node("ReporterAgent", reporter_node)
    
    # 2. Define Control Flow edges
    workflow.set_entry_point("RetrievalAgent")
    workflow.add_edge("RetrievalAgent", "AuditorAgent")
    workflow.add_edge("AuditorAgent", "ReporterAgent")
    workflow.add_edge("ReporterAgent", END)
    
    # 3. Compile graph into a runnable executor
    return workflow.compile()

# Automatically expose the compiled engine when imported
compliance_engine = build_compliance_workflow()
