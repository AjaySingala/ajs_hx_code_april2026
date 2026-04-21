# Estimation Assistant (Business Logic + LLM).
# We now combine deterministic logic + AI explanation.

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

def estimate_project(complexity, users):
    """Simple estimation logic based on inputs"""
    print(f"\n Complexity: {complexity}. Users: {users}")

    base_cost = {"low": 5000, "medium": 10000, "high": 20000}

    calculated_base_cost = base_cost.get(complexity, 10000) + (users * 50)
    print(f"\n Base Cost: {calculated_base_cost}")

    return calculated_base_cost

def explain_estimate(cost, complexity, users):
    """Use LLM to generate business-friendly explanation"""
    prompt = f"""
    A project has:
    - Complexity: {complexity}
    - Users: {users}
    - Estimated Cost: {cost}

    Explain this estimate to a business stakeholder.
    """

    response = client.chat.completions.create(
        model=deployment,
        messages=[
            {"role": "system", "content": "You are a senior delivery manager."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content

# Demo
if __name__ == "__main__":
    complexity = "medium"
    users = 100

    cost = estimate_project(complexity, users)
    explanation = explain_estimate(cost, complexity, users)

    print("Estimated Cost:", cost)
    print("Explanation:\n", explanation)

