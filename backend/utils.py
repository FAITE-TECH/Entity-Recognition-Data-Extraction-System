# backend/utils.py
import re
from datetime import datetime

def extract_amount(text):
    amounts = re.findall(r'\$?\d+(?:,\d{3})*(?:\.\d{2})?', text)
    return [amt.replace('$', '').replace(',', '') for amt in amounts]

def extract_dates(text):
    date_pattern = r'\b(?:\d{1,2}[-/]\d{1,2}[-/]\d{2,4}|\d{1,2} (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d{4})\b'
    return re.findall(date_pattern, text)

def extract_emails(text):
    return re.findall(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text)