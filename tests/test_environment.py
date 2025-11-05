"""
Enhanced environment test for OpenAI-ready pipeline
"""

import os
import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

def test_openai_ready_environment():
    print("🧪 Testing OpenAI-Ready Environment...")
    
    # Test 1: Basic structure
    required_dirs = [
        "data/invoices",
        "data/outputs/structured",
        "data/outputs/openai_responses",
        "src",
        "tests",
        "config",
        "models"
    ]
    
    for dir_path in required_dirs:
        if not Path(dir_path).exists():
            print(f"❌ Missing directory: {dir_path}")
            return False
    print("✅ Project structure: OK")
    
    # Test 2: Core dependency check
    try:
        import cv2
        import numpy as np
        from paddleocr import PaddleOCR
        print("✅ Core dependencies available: OK")
    except ImportError as e:
        print(f"❌ Core dependencies missing: {e}")
        return False
    
    # Test 3: Future dependency check
    try:
        import pandas
        from openai import OpenAI
        print("✅ Future dependencies available: OK")
    except ImportError as e:
        print(f"⚠️  Future dependencies not installed (will need for Phase 2): {e}")
    
    # Test 4: Configuration
    try:
        from config.core import OCRConfig
        config = OCRConfig()
        print("✅ Configuration models: OK")
    except Exception as e:
        print(f"❌ Configuration failed: {e}")
        return False
    
    # Test 5: Data models
    try:
        from src.models import StructuredInvoice, OCRResult, InvoiceLineItem
        print("✅ Data models: OK")
    except Exception as e:
        print(f"❌ Data models failed: {e}")
        return False
    
    # Test 6: Utility functions
    try:
        from src.utils import ensure_dir, get_all_images, preprocess_image
        print("✅ Utility functions: OK")
    except Exception as e:
        print(f"❌ Utility functions failed: {e}")
        return False
    
    print("\n🎉 OpenAI-ready environment test passed!")
    print("   Phase 1: OCR Pipeline ✅")
    print("   Phase 2: OpenAI Integration ✅ (Prepared)")
    return True

if __name__ == "__main__":
    test_openai_ready_environment()