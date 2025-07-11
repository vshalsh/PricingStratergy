import streamlit as st
import requests
import pandas as pd

API_URL = "http://localhost:8000"

st.set_page_config(page_title="AI Pricing Optimization POC", layout="wide")
st.title("AI-Powered Pricing Optimization - POC")

if st.button("Generate Dummy Product Data"):
    products = requests.get(f"{API_URL}/generate-data").json()
    df = pd.DataFrame(products)
    st.session_state['products'] = df

if 'products' in st.session_state:
    st.subheader("Product Data")
    df = st.session_state['products']
    st.dataframe(df, use_container_width=True)
    idx = st.selectbox("Select Product for Recommendation", df.index)
    prod = df.loc[idx]
    if st.button("Get Price Recommendation"):
        payload = prod.to_dict()
        payload['competitor_prices'] = list(payload['competitor_prices'])
        rec = requests.post(f"{API_URL}/recommend-price", json=payload).json()
        st.write(f"**Recommended Price:** ${rec['recommended_price']} \n\n _{rec['explanation']}_")
else:
    st.info("Click 'Generate Dummy Product Data' to start.")

st.divider()
st.subheader("💬 Ask Pricing Agent (LLM)")

q = st.text_input("Type your pricing or strategy question:")
if st.button("Ask Agent") and q:
    resp = requests.post(f"{API_URL}/ask-agent", json={"question": q}).json()
    st.write(resp["answer"])
