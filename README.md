# 📄 Entity Recognition & Data Extraction System

An AI-powered system to **automatically extract key entities** (e.g., company names, dates, amounts, payment terms, product details) from **invoices, contracts, and other documents** using **Natural Language Processing (NLP)** and **Optical Character Recognition (OCR)**.

Built with **spaCy**, **Streamlit**, and **Tesseract OCR**, this tool provides a user-friendly web interface for uploading documents and viewing structured extracted data.

---

## 🎯 Features

- ✅ **Entity Recognition**: Extract company names, persons, addresses, dates, amounts, emails.
- ✅ **Payment Terms Detection**: Rule-based identification of payment conditions (e.g., "Net 30").
- ✅ **Product & Service Extraction**: Identify line items and descriptions.
- ✅ **PDF Support**: Works with both **searchable** and **scanned PDFs**.
- ✅ **OCR Integration**: Uses **Tesseract** and **pdf2image** to process scanned documents.
- ✅ **User-Friendly UI**: Built with **Streamlit** for easy interaction.
- ✅ **Modular Design**: Clean separation of OCR, NLP, and frontend logic.

---

## 🖼️ Screenshot (Example UI)

![Streamlit UI Example](assets/screenshot.png)

> _Upload a document → Extract entities → View results in a clean layout._

---

## 📁 File Structure

```
entity_extraction_system/
│
├── app.py # Streamlit frontend
├── backend/
│ ├── init.py
│ ├── extractor.py # Main extraction logic
│ ├── ocr.py # OCR for scanned PDFs
│ ├── nlp_model.py # Loads spaCy NLP model
│ └── utils.py # Helper functions (dates, amounts, etc.)
├── models/
│ └── spacy_model/ # (Optional) Custom-trained NER model
├── data/
│ └── uploaded/ # Temporary storage for uploaded files
├── requirements.txt # Python dependencies
├── README.md # This file
└── sample_invoice.txt # Example test file
```

---

## 🧰 Technologies Used

| Tool/Package     | Purpose                                              |
| ---------------- | ---------------------------------------------------- |
| **Streamlit**    | Web frontend for document upload and result display  |
| **spaCy**        | NLP engine for Named Entity Recognition (NER)        |
| **pdfplumber**   | Extract text from searchable PDFs                    |
| **pdf2image**    | Convert PDF pages to images for OCR                  |
| **PyTesseract**  | OCR engine for scanned documents                     |
| **Transformers** | Optional: for advanced models (e.g., LayoutLM, BERT) |
| **Python**       | Backend logic and data processing                    |

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone
cd entity-extraction-system
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

> 💡 **Note**: If \`en_core_web_sm\` is missing:

```bash
python -m spacy download en_core_web_sm
```

### 3. Install System Dependencies (OCR)

#### 🔹 For OCR (Tesseract & Poppler)

- **Tesseract OCR**: https://github.com/tesseract-ocr/tesseract

  - Windows: Download installer
  - macOS: \`brew install tesseract\`
  - Linux: \`sudo apt-get install tesseract-ocr\`

- **Poppler** (for \`pdf2image\`):
  - Windows: Download from [poppler releases](https://github.com/oschwartz10612/poppler-windows)
  - macOS: \`brew install poppler\`
  - Linux: \`sudo apt-get install poppler-utils\`

> ✅ Verify installation:

```bash
tesseract --version
pdfinfo  # should work if poppler is installed
```

### 4. Run the App

```bash
streamlit run app.py
```

Open your browser at: \`http://localhost:8501\`

---

## 📤 How to Use

1. Open the app in your browser.
2. Click **"Upload PDF or TXT document"**.
3. Select a file (e.g., invoice, contract).
4. Wait for processing — the system will:
   - Extract text (directly or via OCR)
   - Detect entities using NLP and rules
5. View structured results in the UI:
   - Companies, persons, dates, amounts, payment terms, etc.

---

## 🧪 Sample Test File

Use \`sample_invoice.txt\` to test:

```
Invoice from: TechNova Solutions Inc.
Address: 123 Innovation Drive, San Francisco, CA 94107
Date: 05/04/2025
Due Date: Net 30 days
Total Amount: \$2,499.99
Email: billing@technova.com
Payment terms: Wire transfer within 30 days.
Services: Cloud Hosting (12 months), API Support Package
```

---

## ⚙️ Customization & Extensions

### 🔹 Train a Custom NER Model

Improve accuracy by training spaCy on domain-specific contracts.

```bash
python train_ner.py
```

> Save model to \`models/spacy_model\` to be auto-loaded.

### 🔹 Add Support for More Entities

Edit \`backend/extractor.py\` to detect:

- VAT numbers
- Invoice IDs
- Delivery terms

### 🔹 Export Results

Add a button to export results as:

- CSV
- JSON
- Excel

Example:

```python
st.download_button("📥 Download JSON", data=json.dumps(result), file_name="extracted.json")
```

### 🔹 Support Images (JPG/PNG)

Modify \`app.py\` to accept images and apply OCR directly.

---

## 🛡️ Security & Best Practices

- ✅ Files are saved temporarily in \`data/uploaded/\`
- ✅ File types restricted to \`.pdf\`, \`.txt\`
- ✅ Sensitive data handling: Avoid storing PII
- 🔒 For production: Add file sanitization, size limits, and UUID-based naming

---

## 📈 Future Roadmap

- [ ] Support for multi-page contracts
- [ ] Table extraction (using \`camelot\` or \`pymupdf\`)
- [ ] Integration with cloud storage (Google Drive, S3)
- [ ] REST API backend (FastAPI)
- [ ] Multilingual support (Spanish, German, etc.)
- [ ] Confidence scoring for extractions

---

## 📜 License

MIT License. See (LICENSE) for details.

---

## 🙌 Contributing

Contributions are welcome! Please:

1. Fork the repo
2. Create a feature branch
3. Open a pull request

---

## 📧 Contact

For questions or feedback:

- **Email**:
- **GitHub**: [@yourusername](https://github.com/yourusername)

![alt text](image.png)
