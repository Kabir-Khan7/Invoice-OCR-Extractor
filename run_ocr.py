#!/usr/bin/env python3
"""
Project Runner Script - Always runs from the correct directory
"""

import os
import sys
from pathlib import Path

def main():
    """Main runner function"""
    # Ensure we're in the project root directory
    project_root = Path(__file__).parent
    os.chdir(project_root)
    
    print(f"🏁 Running from: {project_root}")
    
    # Now import and run our OCR pipeline
    try:
        from src.invoice_ocr import main as ocr_main
        ocr_main()
    except Exception as e:
        print(f"❌ Error running OCR pipeline: {e}")
        print("\n💡 Troubleshooting tips:")
        print("1. Make sure all dependencies are installed: pip install -r requirements.txt")
        print("2. Check that you have invoice images in data/invoices/")
        print("3. Verify PaddleOCR is working properly")

if __name__ == "__main__":
    main()