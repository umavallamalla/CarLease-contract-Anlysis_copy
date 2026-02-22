"""VIN Validation Module"""

def validate_vin(vin: str):
    """
    Validates a VIN (Vehicle Identification Number).
    Returns validation result as a dictionary.
    """
    if not vin or vin == "UNKNOWN":
        return {
            "is_valid": False,
            "message": "VIN is missing or unknown",
            "status": "invalid"
        }
    
    # Check VIN length (should be 17 characters)
    if len(vin) != 17:
        return {
            "is_valid": False,
            "message": f"VIN must be 17 characters, got {len(vin)}",
            "status": "invalid"
        }
    
    # Check VIN format (alphanumeric, no I, O, Q)
    invalid_chars = ['I', 'O', 'Q']
    if any(char in vin.upper() for char in invalid_chars):
        return {
            "is_valid": False,
            "message": "VIN contains invalid characters (I, O, Q not allowed)",
            "status": "invalid"
        }
    
    # Check if VIN is alphanumeric
    if not vin.isalnum():
        return {
            "is_valid": False,
            "message": "VIN must contain only alphanumeric characters",
            "status": "invalid"
        }
    
    return {
        "is_valid": True,
        "message": "VIN is valid",
        "status": "valid",
        "vin": vin
    }
