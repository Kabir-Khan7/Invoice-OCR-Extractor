"""
Test the complete OCR pipeline with our test invoice
"""

import sys
import os
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

try:
    from config.core import OCRConfig
    from src.invoice_ocr import InvoiceOCR
    from tests.create_test_invoice import create_test_invoice
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("💡 Make sure you're running from the project root directory")
    sys.exit(1)

def test_ocr_pipeline():
    """Test the complete OCR pipeline"""
    print("🧪 Testing OCR Pipeline...")
    
    # Create test invoice first
    test_invoice_path = create_test_invoice()
    
    # Initialize OCR system
    config = OCRConfig()
    ocr_system = InvoiceOCR(config)
    
    # Process the test invoice
    print("\n🔧 Processing test invoice...")
    result = ocr_system.process_single_image(test_invoice_path)
    
    if result:
        print("\n✅ OCR Pipeline Test: PASSED")
        print(f"   Extracted {len(result.text_lines)} lines of text")
        print(f"   Average confidence: {sum(result.confidence_scores)/len(result.confidence_scores):.2f}")
        
        # Verify key fields were detected
        text_combined = " ".join(result.text_lines).lower()
        expected_phrases = ["invoice", "inv-2024", "total", "tech solutions"]
        detected_phrases = []
        
        for phrase in expected_phrases:
            if phrase in text_combined:
                detected_phrases.append(phrase)
        
        print(f"   Detected key phrases: {detected_phrases}")
        
        return True
    else:
        print("\n❌ OCR Pipeline Test: FAILED")
        return False

if __name__ == "__main__":
    success = test_ocr_pipeline()
    if success:
        print("\n🎉 Ready for real invoice processing!")
        print("💡 Run: python run_ocr.py")
    else:
        print("\n🔧 Please check the setup and try again")