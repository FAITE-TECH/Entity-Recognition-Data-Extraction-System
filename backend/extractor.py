# backend/extractor.py
from .nlp_model import process_text
from .ocr import pdf_to_text_ocr
from .utils import extract_amount, extract_dates, extract_emails
import pdfplumber
import os
import re

def extract_text_from_pdf(pdf_path):
    """Extract text from searchable PDF."""
    text = ""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
    except Exception as e:
        print(f"Error reading PDF: {e}")
    return text

def extract_entities(text):
    """Extract structured entities using NLP + rules."""
    doc = process_text(text)

    entities = {
        "companies": [],
        "persons": [],
        "addresses": [],
        "amounts": extract_amount(text),
        "dates": extract_dates(text),
        "emails": extract_emails(text),
        "payment_terms": [],
        "products": []
    }

    # Extract spaCy NER
    for ent in doc.ents:
        if ent.label_ == "ORG":
            entities["companies"].append(ent.text)
        elif ent.label_ == "PERSON":
            entities["persons"].append(ent.text)
        elif ent.label_ == "GPE":
            entities["addresses"].append(ent.text)

    # Simple rule-based: look for "Payment terms", "Due in X days"
    payment_keywords = ["payment terms", "due in", "net ", "payment due"]
    lines = text.lower().split('\n')
    for line in lines:
        if any(kw in line for kw in payment_keywords):
            entities["payment_terms"].append(line.strip())

    # Look for product-like lines (digits + words + price)
    product_pattern = r'\d+\s+[A-Za-z\s]+\$\d+'
    products = re.findall(product_pattern, text, re.IGNORECASE)
    entities["products"] = [p.strip() for p in products]

    # Deduplicate
    for key in entities:
        if isinstance(entities[key], list):
            entities[key] = list(set(entities[key]))

    return entities

def process_document(file_path):
    """Main function to process uploaded document."""
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        # Try direct text extraction first
        text = extract_text_from_pdf(file_path)
        if len(text.strip()) < 100:  # Likely scanned
            text = pdf_to_text_ocr(file_path)
    else:
        with open(file_path, 'r') as f:
            text = f.read()

    return extract_entities(text)