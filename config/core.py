"""
Enhanced Configuration for OpenAI-ready OCR Pipeline
"""

class OCRConfig:
    """Phase 1: Core OCR Configuration"""
    # Paths
    INPUT_DIR = "data/invoices"
    OUTPUT_TEXT_DIR = "data/outputs/texts" 
    OUTPUT_IMAGE_DIR = "data/outputs/images"
    OUTPUT_DEBUG_DIR = "data/outputs/debug"
    OUTPUT_STRUCTURED_DIR = "data/outputs/structured"
    
    # OCR Settings
    RESIZE_SCALE = 2
    OCR_LANG = 'en'
    USE_GPU = False
    CONFIDENCE_THRESHOLD = 0.5
    
    # Image Preprocessing
    CONTRAST_ALPHA = 1.3
    CONTRAST_BETA = 10
    
    # Debug
    SAVE_DEBUG_IMAGES = True
    LOG_LEVEL = "INFO"

class OpenAIConfig:
    """Phase 2: OpenAI Preparation"""
    # Field extraction targets
    EXTRACT_FIELDS = [
        "invoice_number", 
        "invoice_date", 
        "vendor_name", 
        "total_amount", 
        "tax_amount",
        "due_date",
        "payment_terms"
    ]
    
    # Output formats
    OUTPUT_FORMATS = ["json", "csv", "excel"]
    
    # API Settings (to be configured later)
    API_KEY = ""  # Will be set via environment variable
    MODEL_NAME = "gpt-4"  # Default model
    MAX_TOKENS = 2000
    
    # Field validation rules
    FIELD_VALIDATION = {
        "invoice_number": {"type": "string", "required": True},
        "invoice_date": {"type": "date", "required": True},
        "total_amount": {"type": "currency", "required": True},
        "vendor_name": {"type": "string", "required": False},
        "tax_amount": {"type": "currency", "required": False}
    }