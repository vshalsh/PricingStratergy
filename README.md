# AI Pricing Optimization POC

A plug-and-play demo for pricing optimization with agentic AI using FastAPI, Streamlit, and Ollama/Mistral for LLM interaction.

## Features
- Generate dummy product/market/competitor data
- AI-powered price recommendations (API or UI)
- Ask LLM agent about pricing strategy (Ollama/Mistral)

## Why Ollama? (Agentic AI Power)

This project uses [Ollama](https://ollama.com/) to run a local Large Language Model (LLM) as the core “agent” behind the scenes.
- **Ollama acts as the brain:** Every time you ask a pricing, strategy, or business question, the LLM agent in Ollama provides an answer, recommendation, or workflow.
- **Fully local, private, and open-source.**
- **Agentic, not just AI:** The system can reason, explain, suggest, and be extended to take real actions, not just make predictions.

**Typical Agentic Interactions Supported:**
- Explain or justify pricing recommendations
- Suggest strategies based on business scenarios
- Draft emails, reports, or alerts
- (Extendable) Act by calling APIs or updating systems as an agent

## Usage

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Start the API

```bash
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
```

### 3. Start the UI

```bash
streamlit run ui/app.py
```

### 4. (Optional) Ollama LLM Setup
- Install Ollama: https://ollama.com/
- Pull and run model:
    ollama pull mistral
    ollama serve

---

**MIT License – No warranty, use at your own risk**
