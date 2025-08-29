# backend/ocr.py
from pdf2image import convert_from_path
import pytesseract
import tempfile
import os

def pdf_to_text_ocr(pdf_path):
    """Convert scanned PDF to text using OCR."""
    with tempfile.TemporaryDirectory() as path:
        images = convert_from_path(pdf_path, output_folder=path)
        text = ""
        for image in images:
            text += pytesseract.image_to_string(image) + "\n"
    return text