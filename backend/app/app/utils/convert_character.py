import unicodedata

def normalize_for_comparison(text):
    if text is None:
        return ""
    
    text = str(text)
    
    # Apply NFC normalization (macOS default form)
    normalized = unicodedata.normalize('NFC', text)
    
    # Trim whitespace
    normalized = normalized.strip()
    
    # Only do this if you're having issues with width variations
    normalized = unicodedata.normalize('NFKC', normalized)
    
    return normalized