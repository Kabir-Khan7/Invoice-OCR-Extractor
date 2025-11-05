"""
Data models for OpenAI-ready structured extraction
"""

from typing import Optional, List, Dict, Any

class InvoiceLineItem:
    """Model for individual line items in invoices"""
    def __init__(self, description: str, quantity: Optional[int] = None, 
        unit_price: Optional[float] = None, total_price: Optional[float] = None):
        self.description = description
        self.quantity = quantity
        self.unit_price = unit_price
        self.total_price = total_price
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "description": self.description,
            "quantity": self.quantity,
            "unit_price": self.unit_price,
            "total_price": self.total_price
        }

class StructuredInvoice:
    """Complete structured invoice data model for OpenAI extraction"""
    def __init__(self):
        self.invoice_number = None
        self.invoice_date = None
        self.due_date = None
        self.vendor_name = None
        self.vendor_address = None
        self.customer_name = None
        self.customer_address = None
        self.subtotal = None
        self.tax_amount = None
        self.total_amount = None
        self.currency = "USD"
        self.line_items = []
        self.payment_terms = None
        self.notes = None
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "invoice_number": self.invoice_number,
            "invoice_date": self.invoice_date,
            "due_date": self.due_date,
            "vendor_name": self.vendor_name,
            "vendor_address": self.vendor_address,
            "customer_name": self.customer_name,
            "customer_address": self.customer_address,
            "subtotal": self.subtotal,
            "tax_amount": self.tax_amount,
            "total_amount": self.total_amount,
            "currency": self.currency,
            "line_items": [item.to_dict() for item in self.line_items],
            "payment_terms": self.payment_terms,
            "notes": self.notes
        }

class OCRResult:
    """Enhanced OCR result with OpenAI preparation"""
    def __init__(self, image_path: str, text_lines: List[str], 
        confidence_scores: List[float], processing_time: float):
        self.image_path = image_path
        self.text_lines = text_lines
        self.confidence_scores = confidence_scores
        self.processing_time = processing_time
        self.extracted_fields = {}  # For future OpenAI results
    
    def to_openai_prompt(self) -> str:
        """Convert OCR results to prompt for OpenAI"""
        prompt = f"""
        Extract structured information from this invoice text:
        
        {' '.join(self.text_lines)}
        
        Please extract the following fields if available:
        - Invoice Number
        - Invoice Date  
        - Vendor Name
        - Total Amount
        - Tax Amount
        - Due Date
        - Any line items with descriptions and amounts
        
        Return the results in JSON format.
        """
        return prompt
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "image_path": self.image_path,
            "text_lines": self.text_lines,
            "confidence_scores": self.confidence_scores,
            "processing_time": self.processing_time,
            "extracted_fields": self.extracted_fields
        }