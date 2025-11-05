"""
Main OCR Pipeline for Invoice Processing
OpenAI-ready implementation with structured output
"""

import os
import sys
import cv2
import time
import json
from pathlib import Path
from datetime import datetime

# Add the project root to Python path for imports
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

try:
    from paddleocr import PaddleOCR
    from config.core import OCRConfig
    from src.utils import (
        ensure_dir, get_all_images, preprocess_image,
        save_ocr_results, create_visualization, save_structured_results
    )
    from src.models import OCRResult
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("💡 Make sure you're running from the project root directory")
    sys.exit(1)


class InvoiceOCR:
    def __init__(self, config: OCRConfig):
        self.config = config
        self.ocr_engine = None
        self.setup_ocr()
        self.setup_directories()
    
    def setup_ocr(self):
        """Initialize PaddleOCR engine with optimized settings"""
        print("🚀 Initializing PaddleOCR...")
        try:
            self.ocr_engine = PaddleOCR(
                lang=self.config.OCR_LANG,
                use_angle_cls=True,  # Keep this for text angle classification
                # Remove use_textline_orientation as it conflicts with use_angle_cls
                use_gpu=self.config.USE_GPU,
                show_log=False,
                rec_model_dir=None,  # Use default models
                det_model_dir=None   # Use default models
            )
            print("✅ PaddleOCR initialized successfully!")
        except Exception as e:
            print(f"❌ Failed to initialize PaddleOCR: {e}")
            print("💡 Trying alternative configuration...")
            # Fallback configuration
            try:
                self.ocr_engine = PaddleOCR(
                    lang=self.config.OCR_LANG,
                    use_gpu=self.config.USE_GPU,
                    show_log=False
                )
                print("✅ PaddleOCR initialized with fallback configuration!")
            except Exception as e2:
                print(f"❌ Fallback initialization also failed: {e2}")
                raise
    
    def setup_directories(self):
        """Ensure all output directories exist"""
        ensure_dir(self.config.INPUT_DIR)
        ensure_dir(self.config.OUTPUT_TEXT_DIR)
        ensure_dir(self.config.OUTPUT_IMAGE_DIR)
        ensure_dir(self.config.OUTPUT_DEBUG_DIR)
        ensure_dir(self.config.OUTPUT_STRUCTURED_DIR)
        print("✅ All directories verified!")
    
    def process_single_image(self, image_path: Path):
        """Process a single invoice image with enhanced OCR"""
        print(f"\n📄 Processing: {image_path.name}")
        
        try:
            start_time = time.time()
            
            # Step 1: Preprocess image
            original, resized, preprocessed = preprocess_image(
                image_path, self.config, debug=self.config.SAVE_DEBUG_IMAGES
            )
            
            # Step 2: Run OCR with confidence scoring
            text_lines, confidence_scores = self.run_ocr(preprocessed)
            
            processing_time = time.time() - start_time
            
            if not text_lines:
                print("⚠️  No text detected in the image")
                return None
            
            # Step 3: Create enhanced OCR result
            ocr_result = OCRResult(
                image_path=str(image_path),
                text_lines=text_lines,
                confidence_scores=confidence_scores,
                processing_time=processing_time
            )
            
            # Step 4: Save various output formats
            self.save_results(ocr_result, original, preprocessed, image_path.name)
            
            # Step 5: Print summary
            self.print_processing_summary(ocr_result, image_path.name)
            
            return ocr_result
            
        except Exception as e:
            print(f"❌ Error processing {image_path.name}: {e}")
            return None
    
    def run_ocr(self, image):
        """Run OCR on preprocessed image with confidence filtering"""
        try:
            results = self.ocr_engine.ocr(image, cls=True)
            
            text_data = []
            confidence_scores = []
            
            if results is None:
                return text_data, confidence_scores
            
            for line in results:
                if line is None:
                    continue
                for word_info in line:
                    try:
                        # PaddleOCR returns: [[[x1, y1], [x2, y2], [x3, y3], [x4, y4]], (text, confidence)]
                        if len(word_info) >= 2:
                            text = word_info[1][0]
                            confidence = word_info[1][1]
                            
                            # Apply confidence threshold
                            if confidence >= self.config.CONFIDENCE_THRESHOLD:
                                text_data.append(text)
                                confidence_scores.append(confidence)
                            else:
                                print(f"🔍 Low confidence skipped: '{text}' ({confidence:.2f})")
                                
                    except Exception as e:
                        print(f"⚠️  Skipped word due to error: {e}")
                        continue
            
            return text_data, confidence_scores
            
        except Exception as e:
            print(f"❌ OCR processing failed: {e}")
            return [], []
    
    def save_results(self, ocr_result, original, processed, image_name):
        """Save all output formats: text, images, and structured data"""
        # Save raw text
        text_file = save_ocr_results(
            ocr_result.text_lines, self.config.OUTPUT_TEXT_DIR, image_name
        )
        
        # Save visualization
        viz_file = create_visualization(
            original, processed, ocr_result.text_lines,
            self.config.OUTPUT_IMAGE_DIR, image_name
        )
        
        # Save structured data for OpenAI
        structured_file = save_structured_results(
            ocr_result, self.config.OUTPUT_STRUCTURED_DIR, image_name
        )
        
        print(f"✅ Text saved: {text_file}")
        print(f"✅ Visualization saved: {viz_file}")
        print(f"✅ Structured data saved: {structured_file}")
    
    def print_processing_summary(self, ocr_result, image_name):
        """Print a clean summary of processing results"""
        print(f"⏱️  Processed in {ocr_result.processing_time:.2f}s")
        print(f"📝 {len(ocr_result.text_lines)} lines extracted")
        
        # Show confidence statistics
        if ocr_result.confidence_scores:
            avg_confidence = sum(ocr_result.confidence_scores) / len(ocr_result.confidence_scores)
            print(f"🎯 Average confidence: {avg_confidence:.2f}")
        
        # Preview first few lines
        print("\n🔍 Text Preview:")
        for i, line in enumerate(ocr_result.text_lines[:3], 1):
            preview = line[:60] + "..." if len(line) > 60 else line
            print(f"   {i}. {preview}")
        
        if len(ocr_result.text_lines) > 3:
            print(f"   ... and {len(ocr_result.text_lines) - 3} more lines")
    
    def process_batch(self, input_dir: str = None):
        """Process all images in a directory with batch reporting"""
        if input_dir is None:
            input_dir = self.config.INPUT_DIR
        
        image_files = get_all_images(input_dir)
        
        if not image_files:
            print(f"❌ No images found in {input_dir}")
            print(f"💡 Please place invoice images in: {Path(input_dir).absolute()}")
            return []
        
        print(f"🎯 Found {len(image_files)} images to process")
        
        results = []
        successful_processing = 0
        
        for image_path in image_files:
            result = self.process_single_image(image_path)
            if result:
                results.append(result)
                successful_processing += 1
        
        # Batch summary
        self.print_batch_summary(results, successful_processing, len(image_files))
        
        return results
    
    def print_batch_summary(self, results, successful, total):
        """Print comprehensive batch processing summary"""
        print(f"\n{'='*50}")
        print("🎉 BATCH PROCESSING COMPLETE!")
        print(f"{'='*50}")
        
        print(f"📊 Summary:")
        print(f"   • Total images: {total}")
        print(f"   • Successfully processed: {successful}")
        print(f"   • Failed: {total - successful}")
        
        if results:
            total_lines = sum(len(r.text_lines) for r in results)
            total_time = sum(r.processing_time for r in results)
            avg_confidence = sum(
                sum(r.confidence_scores) / len(r.confidence_scores) 
                for r in results if r.confidence_scores
            ) / len(results)
            
            print(f"   • Total text lines: {total_lines}")
            print(f"   • Total processing time: {total_time:.2f}s")
            print(f"   • Average confidence: {avg_confidence:.2f}")
        
        print(f"\n📁 Output Locations:")
        print(f"   • Texts: {Path(self.config.OUTPUT_TEXT_DIR).absolute()}")
        print(f"   • Images: {Path(self.config.OUTPUT_IMAGE_DIR).absolute()}")
        print(f"   • Structured: {Path(self.config.OUTPUT_STRUCTURED_DIR).absolute()}")
        print(f"   • Debug: {Path(self.config.OUTPUT_DEBUG_DIR).absolute()}")


def main():
    """Main execution function"""
    print("🏁 Starting Invoice OCR Pipeline...")
    print("   Phase 1: Core OCR Processing")
    print("   Phase 2: OpenAI Integration Ready")
    print("-" * 50)
    
    # Initialize configuration and OCR system
    config = OCRConfig()
    ocr_system = InvoiceOCR(config)
    
    # Process all images in the input directory
    results = ocr_system.process_batch()
    
    # Final message
    if results:
        print(f"\n🎯 Next step: Run OpenAI field extraction on structured data")
        print(f"💡 Check: {Path(config.OUTPUT_STRUCTURED_DIR).absolute()}")
    else:
        print(f"\n💡 Tip: Place invoice images in {Path(config.INPUT_DIR).absolute()}")


if __name__ == "__main__":
    main()