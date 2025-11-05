"""
Utility functions for OCR pipeline
"""

import os
import cv2
import numpy as np
import json
from pathlib import Path

def ensure_dir(directory: str) -> None:
    """Create directory if it doesn't exist"""
    Path(directory).mkdir(parents=True, exist_ok=True)

def get_all_images(input_dir: str):
    """Get all image files from input directory"""
    image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.tif'}
    image_files = []
    
    input_path = Path(input_dir)
    if not input_path.exists():
        print(f"⚠️  Input directory not found: {input_dir}")
        return image_files
    
    for file_path in input_path.iterdir():
        if file_path.is_file() and file_path.suffix.lower() in image_extensions:
            image_files.append(file_path)
    
    return sorted(image_files)

def preprocess_image(image_path, config, debug: bool = False):
    """
    Enhanced preprocessing for invoice images
    Returns: (original, resized, preprocessed)
    """
    img = cv2.imread(str(image_path))
    if img is None:
        raise FileNotFoundError(f"Image not found or cannot be read: {image_path}")

    # Store original for visualization
    original = img.copy()
    
    # Resize for better text detection
    if config.RESIZE_SCALE != 1:
        new_width = int(img.shape[1] * config.RESIZE_SCALE)
        new_height = int(img.shape[0] * config.RESIZE_SCALE)
        img_resized = cv2.resize(img, (new_width, new_height), interpolation=cv2.INTER_CUBIC)
    else:
        img_resized = img.copy()

    # Mild contrast enhancement
    enhanced = cv2.convertScaleAbs(img_resized, alpha=config.CONTRAST_ALPHA, beta=config.CONTRAST_BETA)

    if debug and config.SAVE_DEBUG_IMAGES:
        debug_img = cv2.hconcat([img_resized, enhanced])
        debug_path = Path(config.OUTPUT_DEBUG_DIR) / f"preprocess_{image_path.stem}.jpg"
        cv2.imwrite(str(debug_path), debug_img)
        print(f"📊 Debug image saved: {debug_path}")

    return original, img_resized, enhanced

def save_ocr_results(text_lines, output_path: str, image_name: str):
    """Save OCR results to text file"""
    ensure_dir(output_path)
    
    text_file = Path(output_path) / f"{Path(image_name).stem}_ocr.txt"
    
    with open(text_file, "w", encoding="utf-8") as f:
        f.write(f"OCR Results for: {image_name}\n")
        f.write("=" * 50 + "\n\n")
        for i, line in enumerate(text_lines, start=1):
            f.write(f"{i:02d}. {line}\n")
    
    return text_file

def create_visualization(original, processed, ocr_results, output_path: str, image_name: str):
    """Create side-by-side visualization with OCR results overlay"""
    ensure_dir(output_path)
    
    # Resize original to match processed size if needed
    if original.shape != processed.shape:
        original_resized = cv2.resize(original, (processed.shape[1], processed.shape[0]))
    else:
        original_resized = original
    
    # Create side-by-side
    combined = cv2.hconcat([original_resized, processed])
    
    # Add text overlay with first few OCR results
    overlay = combined.copy()
    y_offset = 30
    for i, line in enumerate(ocr_results[:8]):  # Show first 8 lines
        text = f"{i+1:1d}. {line[:40]}..." if len(line) > 40 else f"{i+1:1d}. {line}"
        cv2.putText(overlay, text, (10, y_offset), 
        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)
        y_offset += 25
    
    # Save the visualization
    output_file = Path(output_path) / f"{Path(image_name).stem}_result.jpg"
    cv2.imwrite(str(output_file), overlay)
    
    return output_file

def save_structured_results(ocr_result, output_path: str, image_name: str):
    """Save structured results for future OpenAI processing"""
    ensure_dir(output_path)
    
    structured_file = Path(output_path) / f"{Path(image_name).stem}_structured.json"
    
    with open(structured_file, "w", encoding="utf-8") as f:
        json.dump(ocr_result.to_dict(), f, indent=2, ensure_ascii=False)
    
    return structured_file