"""
Create a test invoice image to verify our OCR pipeline
"""

import cv2
import numpy as np
from pathlib import Path

def create_test_invoice():
    """Create a realistic test invoice for OCR testing"""
    # Create a white background
    height, width = 800, 600
    img = np.ones((height, width, 3), dtype=np.uint8) * 255
    
    # Define colors
    black = (0, 0, 0)
    dark_gray = (50, 50, 50)
    blue = (255, 0, 0)
    red = (0, 0, 255)
    
    # Font settings
    font_large = cv2.FONT_HERSHEY_DUPLEX
    font_medium = cv2.FONT_HERSHEY_SIMPLEX
    font_small = cv2.FONT_HERSHEY_SIMPLEX
    
    # Add header
    cv2.putText(img, "INVOICE", (50, 60), font_large, 1.5, black, 2)
    cv2.putText(img, "INV-2024-001", (400, 60), font_medium, 1, black, 2)
    
    # Add company info
    cv2.putText(img, "Tech Solutions Inc.", (50, 120), font_medium, 1, dark_gray, 1)
    cv2.putText(img, "123 Business Ave", (50, 150), font_small, 0.7, dark_gray, 1)
    cv2.putText(img, "New York, NY 10001", (50, 180), font_small, 0.7, dark_gray, 1)
    
    # Add invoice details
    cv2.putText(img, "Invoice Date: 2024-01-15", (400, 120), font_small, 0.7, black, 1)
    cv2.putText(img, "Due Date: 2024-02-14", (400, 150), font_small, 0.7, black, 1)
    
    # Add line items table header
    cv2.line(img, (50, 220), (550, 220), black, 2)
    cv2.putText(img, "Description", (50, 210), font_small, 0.7, black, 1)
    cv2.putText(img, "Qty", (350, 210), font_small, 0.7, black, 1)
    cv2.putText(img, "Price", (420, 210), font_small, 0.7, black, 1)
    cv2.putText(img, "Total", (500, 210), font_small, 0.7, black, 1)
    
    # Add line items
    line_items = [
        ("Web Development Services", "10", "$150.00", "$1,500.00"),
        ("UI/UX Design", "5", "$100.00", "$500.00"),
        ("Consulting Hours", "8", "$75.00", "$600.00")
    ]
    
    y_offset = 250
    for desc, qty, price, total in line_items:
        cv2.putText(img, desc, (50, y_offset), font_small, 0.6, dark_gray, 1)
        cv2.putText(img, qty, (350, y_offset), font_small, 0.6, dark_gray, 1)
        cv2.putText(img, price, (420, y_offset), font_small, 0.6, dark_gray, 1)
        cv2.putText(img, total, (500, y_offset), font_small, 0.6, dark_gray, 1)
        y_offset += 40
    
    # Add totals
    cv2.line(img, (50, y_offset + 20), (550, y_offset + 20), black, 1)
    cv2.putText(img, "Subtotal: $2,600.00", (400, y_offset + 50), font_small, 0.7, black, 1)
    cv2.putText(img, "Tax (8%): $208.00", (400, y_offset + 80), font_small, 0.7, black, 1)
    cv2.line(img, (400, y_offset + 90), (550, y_offset + 90), black, 2)
    cv2.putText(img, "TOTAL: $2,808.00", (400, y_offset + 120), font_medium, 0.8, red, 2)
    
    # Add footer
    cv2.putText(img, "Thank you for your business!", (50, height - 50), font_small, 0.7, dark_gray, 1)
    cv2.putText(img, "Payment Terms: Net 30", (400, height - 50), font_small, 0.7, dark_gray, 1)
    
    # Save the test invoice
    output_dir = Path("data/invoices")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    output_path = output_dir / "test_invoice.jpg"
    cv2.imwrite(str(output_path), img)
    
    print(f"✅ Test invoice created: {output_path}")
    print("   This will be used to test our OCR pipeline")
    
    return output_path

if __name__ == "__main__":
    create_test_invoice()