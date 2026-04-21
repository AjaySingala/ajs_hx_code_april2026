# Agent-style Assistant (Decision Making).
# Now we simulate a mini agent that decides:
#   - Q&A: use knowledge
#   - Estimation: run logic

# Set env vars from config.py.
import sys
import os

# Add the folder path (use absolute or relative path).
folder_path = os.path.join(os.path.dirname(__file__), '../..')
sys.path.insert(0, folder_path)

import config

# Start.
import os
from openai import AzureOpenAI
from dotenv import load_dotenv

load_dotenv()

# Initialize Azure OpenAI client
client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT")

def classify_intent(user_input):
    """Classify whether user wants Q&A or estimation"""
    response = client.chat.completions.create(
        model=deployment,
        messages=[
            {"role": "system", "content": "Classify intent: 'qa' or 'estimate'."},
            {"role": "user", "content": user_input}
        ]
    )
    return response.choices[0].message.content.strip().lower()

def estimate_project():
    """Hardcoded estimation example"""
    return 15000

def ask_llm(question):
    """Basic Q&A fallback"""
    response = client.chat.completions.create(
        model=deployment,
        messages=[
            {"role": "system", "content": "You are a business assistant."},
            {"role": "user", "content": question}
        ]
    )
    return response.choices[0].message.content

# Demo
if __name__ == "__main__":
    user_input = "Estimate cost for a medium complexity project with 100 users"

    intent = classify_intent(user_input)
    print("Detected Intent:", intent)

    if "estimate" in intent:
        cost = estimate_project()
        print("Estimated Cost:", cost)
    else:
        print(ask_llm(user_input))
