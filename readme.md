# Invoice OCR Project

A robust OCR pipeline for extracting text from invoices using PaddleOCR and OpenCV, with future OpenAI integration for structured field extraction.

## Features

- 📄 Multi-format image support (JPG, PNG, TIFF, BMP)
- 🔍 Advanced image preprocessing
- 📝 Text extraction with confidence filtering
- 🖼️ Side-by-side result visualization
- 📊 Batch processing capabilities
- 🚀 OpenAI-ready data structure

## Quick Start

1. **Setup Environment**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# OR
venv\Scripts\activate    # Windows

pip install -r requirements.txt