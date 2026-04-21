# Set env vars from config.py.
import sys
import os

# Add the folder path (use absolute or relative path).
folder_path = os.path.join(os.path.dirname(__file__), '../..')
sys.path.insert(0, folder_path)

import config

# Start.
import os
import streamlit as st
from openai import AzureOpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Azure OpenAI client
client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT")

# ---------------------------
# Helper Functions
# ---------------------------

def ask_llm(question):
    """Basic LLM Q&A"""
    response = client.chat.completions.create(
        model=deployment,
        messages=[
            {"role": "system", "content": "You are a helpful business assistant."},
            {"role": "user", "content": question}
        ]
    )
    return response.choices[0].message.content


def load_knowledge():
    """Load enterprise knowledge"""
    return """
    Claims Processing:
    Claims are validated, assessed, and approved for payout.

    Underwriting:
    Risk evaluation before issuing a policy.

    Fraud Detection:
    Identifying suspicious claims using rules and AI.
    """


def ask_with_context(question):
    """RAG-style Q&A"""
    context = load_knowledge()
    response = client.chat.completions.create(
        model=deployment,
        messages=[
            {"role": "system", "content": "Answer using the provided business context."},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"}
        ]
    )
    return response.choices[0].message.content


def estimate_project(complexity, users):
    """Simple estimation logic"""
    base_cost = {"low": 5000, "medium": 10000, "high": 20000}
    return base_cost.get(complexity, 10000) + (users * 50)


def explain_estimate(cost, complexity, users):
    """LLM explanation for estimate"""
    prompt = f"""
    Project Details:
    - Complexity: {complexity}
    - Users: {users}
    - Cost: {cost}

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


def classify_intent(user_input):
    """Detect intent: QA or Estimate"""
    response = client.chat.completions.create(
        model=deployment,
        messages=[
            {"role": "system", "content": "Classify intent strictly as 'qa' or 'estimate'."},
            {"role": "user", "content": user_input}
        ]
    )
    return response.choices[0].message.content.strip().lower()


# ---------------------------
# UI Layout
# ---------------------------

st.set_page_config(page_title="Agentic AI Demo", layout="wide")

st.title("🚀 Agentic AI for Leaders – Live Demo")
st.write("From AI Components → Business Applications")

user_input = st.text_area("Enter your query:", height=100)

col1, col2, col3, col4 = st.columns(4)

# ---------------------------
# Estimation Inputs (Always Visible)
# ---------------------------

st.subheader("📊 Estimation Inputs")

complexity = st.selectbox("Complexity", ["low", "medium", "high"])
users = st.number_input("Users", value=100)

# ---------------------------
# Buttons (Each = One Step)
# ---------------------------

with col1:
    if st.button("1️⃣ Basic Q&A"):
        if user_input:
            result = ask_llm(user_input)
            st.success(result)

with col2:
    if st.button("2️⃣ Knowledge Q&A"):
        if user_input:
            result = ask_with_context(user_input)
            st.success(result)

with col3:
    if st.button("3️⃣ Estimation"):
        with st.spinner("Calculating estimate..."):
            cost = estimate_project(complexity, users)
            explanation = explain_estimate(cost, complexity, users)

            st.info(f"Estimated Cost: {cost}")
            st.success(explanation)

with col4:
    if st.button("4️⃣ Agent Mode"):
        if user_input:
            intent = classify_intent(user_input)

            st.write(f"🧠 Detected Intent: {intent}")

            if "estimate" in intent:
                cost = estimate_project("medium", 100)
                st.info(f"Estimated Cost: {cost}")
            else:
                result = ask_llm(user_input)
                st.success(result)
