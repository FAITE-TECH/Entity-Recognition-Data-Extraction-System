# backend/nlp_model.py
import spacy
import os

# Try loading custom model, fallback to en_core_web_sm
try:
    nlp = spacy.load("models/spacy_model")  # Custom trained model
    print("Loaded custom spaCy model.")
except:
    print("Custom model not found. Loading en_core_web_sm...")
    try:
        nlp = spacy.load("en_core_web_sm")
    except OSError:
        from spacy.cli import download
        download("en_core_web_sm")
        nlp = spacy.load("en_core_web_sm")

def process_text(text):
    return nlp(text)