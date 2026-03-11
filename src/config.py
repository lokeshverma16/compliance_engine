import os
from dotenv import load_dotenv

def load_environment_config():
    """
    Loads environment variables from a .env file (if present) and
    sets up any global configurations needed for observability.
    """
    # Load from .env file (useful for local development)
    load_dotenv()

    # Validate essential keys are present (basic validation)
    required_keys = [
        "AZURE_OPENAI_API_KEY",
        "AZURE_OPENAI_ENDPOINT",
        "AZURE_OPENAI_DEPLOYMENT",
        "AZURE_SEARCH_ENDPOINT",
        "AZURE_SEARCH_KEY",
        "AZURE_SEARCH_INDEX_NAME"
    ]
    
    missing_keys = [key for key in required_keys if not os.environ.get(key)]
    if missing_keys:
        print(f"Warning: Missing essential environment variables: {', '.join(missing_keys)}")
        print("Please copy .env.example to .env and fill in your keys if you plan to run the code.")

def setup_azure_telemetry():
    """
    Initializes Azure Monitor OpenTelemetry for tracking latency
    and dependencies if the connection string is provided.
    """
    conn_string = os.environ.get("APPLICATIONINSIGHTS_CONNECTION_STRING")
    if conn_string and "your-instrumentation-key" not in conn_string:
         try:
             from azure.monitor.opentelemetry import configure_azure_monitor
             configure_azure_monitor()
             print("Azure Monitor OpenTelemetry configured successfully.")
         except Exception as e:
             print(f"Failed to configure Azure Telemetry: {e}")
    else:
        print("Skipping Azure Telemetry config: Connection string not set or still default.")

# Execute setup on module import
load_environment_config()
setup_azure_telemetry()
