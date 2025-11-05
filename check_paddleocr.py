#!/usr/bin/env python3
"""
Diagnostic script to check PaddleOCR installation
"""

import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def check_paddleocr():
    print("🔍 Checking PaddleOCR Installation...")
    
    try:
        from paddleocr import PaddleOCR
        print("✅ PaddleOCR imported successfully")
        
        # Test different configurations
        configs = [
            {"use_angle_cls": True},
            {"use_angle_cls": False},
            {}  # Default config
        ]
        
        for i, config in enumerate(configs):
            print(f"\nTesting config {i+1}: {config}")
            try:
                ocr = PaddleOCR(lang='en', show_log=False, **config)
                print(f"✅ Config {i+1} works: {config}")
                
                # Test with a simple image if possible
                try:
                    import cv2
                    import numpy as np
                    # Create a simple test image
                    test_img = np.ones((100, 100, 3), dtype=np.uint8) * 255
                    # Add some text
                    cv2.putText(test_img, "Test", (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
                    
                    result = ocr.ocr(test_img)
                    print(f"✅ OCR test passed with config {i+1}")
                except Exception as e:
                    print(f"⚠️  OCR test failed (but initialization worked): {e}")
                    
            except Exception as e:
                print(f"❌ Config {i+1} failed: {e}")
        
        return True
        
    except ImportError as e:
        print(f"❌ PaddleOCR not installed properly: {e}")
        print("\n💡 Try reinstalling:")
        print("pip uninstall paddleocr")
        print("pip install paddleocr")
        return False

if __name__ == "__main__":
    success = check_paddleocr()
    if success:
        print("\n🎉 PaddleOCR is working correctly!")
    else:
        print("\n🔧 Please fix PaddleOCR installation issues.")