# app.py
import streamlit as st
import os
from backend.extractor import process_document
from pathlib import Path

# Set up directories
UPLOAD_FOLDER = "data/uploaded"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

st.set_page_config(page_title="📄 Entity Extractor", layout="wide")
st.title("🔍 AI-Powered Entity Recognition & Data Extraction")
st.markdown("Upload a contract or invoice to extract **company names**, **dates**, **amounts**, **payment terms**, and more.")

# File uploader
uploaded_file = st.file_uploader("Upload PDF or TXT document", type=["pdf", "txt"])

if uploaded_file:
    # Save uploaded file
    file_path = os.path.join(UPLOAD_FOLDER, uploaded_file.name)
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    with st.spinner("Extracting entities..."):
        try:
            result = process_document(file_path)
        except Exception as e:
            st.error(f"Error processing file: {str(e)}")
            result = {}

    # Display results
    st.success("✅ Extraction Complete!")
    st.subheader("Extracted Entities")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🏢 Companies")
        st.write(", ".join(result.get("companies", [])) or "Not found")

        st.markdown("### 🧑 Persons")
        st.write(", ".join(result.get("persons", [])) or "Not found")

        st.markdown("### 📍 Addresses")
        st.write(", ".join(result.get("addresses", [])) or "Not found")

        st.markdown("### 💰 Amounts")
        st.write(", ".join(result.get("amounts", [])) or "Not found")

    with col2:
        st.markdown("### 📅 Dates")
        st.write(", ".join(result.get("dates", [])) or "Not found")

        st.markdown("### 📧 Emails")
        st.write(", ".join(result.get("emails", [])) or "Not found")

        st.markdown("### 💸 Payment Terms")
        for term in result.get("payment_terms", []):
            st.code(term)

        st.markdown("### 🛒 Products")
        st.write(", ".join(result.get("products", [])) or "Not found")

    # Raw text preview
    with st.expander("📄 View Extracted Text"):
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            text = f.read() if uploaded_file.name.endswith(".txt") else "Raw text not available for PDF here."
        st.text_area("Extracted Text", value=text[:2000] + "...", height=200)

    # Optional: Clean up (comment if debugging)
    # os.remove(file_path)