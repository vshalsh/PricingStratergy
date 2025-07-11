# AI Pricing Optimization POC

## Overview

This project is a plug-and-play Proof of Concept (POC) for **AI-driven Pricing Optimization** with an **agentic AI backend**.  
It combines:
- **FastAPI** (REST API for pricing logic and agent interface)
- **Streamlit** (web UI for sales/data teams)
- **Ollama** (local LLM, e.g., Mistral, as an agent for Q&A and reasoning)
- **Scikit-learn/Numpy** for price recommendation logic
- **Dummy Data Generator** for quick demos

---

## Features

- **Simulate market, competitor, and product data** (generate dummy products)
- **AI-powered price recommendation** (predicts optimal price using internal/external signals)
- **Agentic AI assistant** (LLM answers pricing/strategy questions via Ollama/Mistral)
- **Modern web UI** (view/generate data, get predictions, ask agent questions)
- **Open-source, on-premises** (no cloud lock-in, no data leaves your infra)
- **MIT License**—use it freely, no warranty

---

## Architecture

```

\[User / Sales] <--> \[Streamlit UI]
|
v
\[FastAPI Backend]
\|        |         |
\[ML price logic] |   \[Ollama Agent API]
|
\[Ollama LLM (Mistral) running locally]

````

- The UI communicates with FastAPI for all data/prediction/agent queries.
- The agent endpoint in FastAPI talks to Ollama’s local HTTP server to answer questions using your local LLM.

---

## Why Ollama? (Agentic AI Power)

This project uses [Ollama](https://ollama.com/) to run a local Large Language Model (LLM) as the “agent”:
- **No cloud, fully private:** You control the data and models.
- **True agentic interaction:** The LLM (Mistral, Llama 3, etc.) reasons, explains, strategizes—not just predicts numbers.
- **Easy model swaps:** Try different open models as you wish.
- **Extendable for tool use, retrieval, business actions:** Ready for workflows beyond Q&A.

**Example Agent Interactions:**
- “What pricing strategy should I use if demand is rising but inventory is low?”
- “Summarize the key pricing factors for Product 3.”
- “Draft an email to sales about the new price recommendations.”

---

## Quickstart

### 1. Clone and Install

```bash
unzip pricing_opt_ai_full.zip
cd pricing_opt_ai_full
pip install -r requirements.txt
````

### 2. Start the Backend API

```bash
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
```

The FastAPI docs are at [http://localhost:8000/docs](http://localhost:8000/docs)

### 3. Start the UI

```bash
streamlit run ui/app.py
```

The Streamlit app opens automatically (default: [http://localhost:8501](http://localhost:8501))

---

### 4. (Optional) Start Ollama for the Agent

**Install [Ollama](https://ollama.com/) (Windows, Mac, Linux)
Pull a model (Mistral is recommended and default):**

```bash
ollama pull mistral
ollama serve
```

The agent now works at `http://localhost:11434` and is used automatically by the UI and backend.

---

## How to Use

1. **Generate dummy product data** in the UI (simulates products, competitors, demand, etc.)
2. **Select a product** and get an **AI-powered price recommendation**
3. **Ask the agent** anything about pricing, strategy, or sales (e.g., "How should I price Product 2 if competitors are dropping prices?")
4. Use FastAPI endpoints directly for integration with your ERP/e-commerce stack.

---

## Extending the System

* **Swap out the dummy logic for your real data, ERP, or external signals**
* **Upgrade the ML model** with your own regressor, classifier, or RL agent
* **Make the agent truly autonomous:** Add tool use, RAG, notifications, or business actions via FastAPI agent endpoints
* **Integrate memory/retrieval** for context-aware conversations

---

## File Structure

```
pricing_opt_ai_full/
├── api/
│   ├── __init__.py
│   ├── main.py         # FastAPI app
│   ├── model.py        # Pricing logic
│   ├── schemas.py      # Pydantic models
│   ├── dummy_data.py   # Dummy product data generator
│   └── llm_agent.py    # Ollama integration
├── ui/
│   └── app.py          # Streamlit UI
├── requirements.txt
└── README.md
```

---

## API Reference

* `GET /generate-data` – Simulate/generate product data (list of products)
* `POST /recommend-price` – Get recommended price (input: ProductData)
* `POST /ask-agent` – Ask a business/pricing question (input: question string)

---

## License

MIT License

```
MIT License

Copyright (c) 2024 Vishal

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## Attribution

Built by \[Vishal] for AI POC and demo purposes.
You are free to use, modify, and extend—no warranty or guarantee, use at your own risk.

---

## Support and Feedback

For feedback, improvements, or business integration requests, please open an issue or contact the author.

