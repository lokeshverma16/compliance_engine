import json
import uuid
import sys
import os

from src.agent.graph import compliance_engine
import src.config 

def run_compliance_check(video_id: str, transcript: str, ocr_data: str):
    """
    Kicks off the Multi-Agent Orchestration process for a single video.
    """
    print(f"\n{'='*50}")
    print(f"Starting compliance audit tracing for Video ID: {video_id}")
    print(f"{'='*50}")

    inputs = {
        "video_id": video_id,
        "transcript": transcript,
        "ocr_text": ocr_data,
        "retrieved_policies": "",
        "compliance_decision": "",
        "final_report": {}
    }

    # Configuration required by LangGraph for State Tracking
    config = {"configurable": {"thread_id": str(uuid.uuid4())}}
    
    try:
        # LangGraph invoke streams state through Retrieval -> Audit -> Reporter
        # LangSmith will seamlessly intercept and trace this if environment variables are active
        final_state = compliance_engine.invoke(inputs, config=config)
        
        report = final_state.get("final_report", {})
        
        print("\n[RESULT EXECUTED SUCCESSFULLY]")
        print(f"Compliant: {report.get('is_compliant')}")
        if not report.get('is_compliant'):
            print(f"Violations: {', '.join(report.get('violated_policies', []))}")
        print(f"Reasoning: {report.get('reasoning')}")
        
    except Exception as e:
         print(f"Pipeline Execution Failed: {str(e)}")
         print("\nNOTE: Ensure your Azure OpenAI and Azure AI Search endpoints/keys in .env are valid and deployed.")


def main():
    try:
        samples_path = os.path.join(os.path.dirname(__file__), "mock_data", "samples.json")
        with open(samples_path, "r") as f:
            videos = json.load(f)
    except Exception as e:
        print(f"Failed to load mock data: {e}")
        sys.exit(1)

    print("Azure Multi-Modal Compliance Orchestration Engine")
    print("Testing against mock video ingestion queue...\n")
    
    for vid in videos:
        run_compliance_check(
            video_id=vid["video_id"],
            transcript=vid["transcript"],
            ocr_data=vid["ocr_text"]
        )

if __name__ == "__main__":
     main()
