# Add Enterprise Knowledge (Simple RAG).
# We simulate enterprise docs using a text file "knowledge_base.txt".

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

def load_knowledge():
    """Load enterprise knowledge from local file"""
    with open("knowledge_base.txt", "r") as f:
        return f.read()

def ask_with_context(question, context):
    """Ask LLM with additional business context"""
    response = client.chat.completions.create(
        model=deployment,
        messages=[
            {"role": "system", "content": "Answer using the provided context."},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"}
        ]
    )
    return response.choices[0].message.content

# Demo
if __name__ == "__main__":
    kb = load_knowledge()
    q = "Explain fraud detection in insurance"
    print("Q:", q)
    print("A:", ask_with_context(q, kb))
