#!/usr/bin/env python3
"""
Test Runner Script - Runs all tests from project root
"""

import os
import sys
from pathlib import Path

def run_tests():
    """Run all tests from project root"""
    project_root = Path(__file__).parent
    os.chdir(project_root)
    
    print(f"🧪 Running tests from: {project_root}")
    
    # Run environment test
    print("\n" + "="*50)
    print("1. Testing Environment...")
    print("="*50)
    try:
        from tests.test_environment import test_openai_ready_environment
        test_openai_ready_environment()
    except Exception as e:
        print(f"❌ Environment test failed: {e}")
        return False
    
    # Run OCR pipeline test
    print("\n" + "="*50)
    print("2. Testing OCR Pipeline...")
    print("="*50)
    try:
        from tests.test_ocr_pipeline import test_ocr_pipeline
        success = test_ocr_pipeline()
        return success
    except Exception as e:
        print(f"❌ OCR pipeline test failed: {e}")
        return False

if __name__ == "__main__":
    success = run_tests()
    if success:
        print("\n🎉 All tests passed! Your project is ready.")
    else:
        print("\n🔧 Some tests failed. Please check the setup.")
        sys.exit(1)