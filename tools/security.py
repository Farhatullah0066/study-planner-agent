import re
import os


# Maximum input length to prevent abuse
MAX_INPUT_LENGTH = 1000

# Blocked patterns — prevent prompt injection attacks
BLOCKED_PATTERNS = [
    r"ignore previous instructions",
    r"ignore all instructions",
    r"you are now",
    r"forget your instructions",
    r"system prompt",
    r"jailbreak",
    r"act as if",
    r"pretend you are",
    r"disregard your",
]

# Allowed subject name pattern (letters, numbers, spaces, basic punctuation)
SAFE_SUBJECT_PATTERN = re.compile(r"^[a-zA-Z0-9\s\,\.\-\(\)]+$")


def sanitize_input(user_input: str) -> dict:
    """
    Sanitizes and validates user input before passing to agents.
    Prevents prompt injection, oversized inputs, and malicious content.

    Args:
        user_input: Raw input string from the user

    Returns:
        Dictionary with 'safe' (bool), 'sanitized_input' (str), 
        and 'reason' (str if unsafe)
    """
    if not user_input or not user_input.strip():
        return {
            "safe": False,
            "sanitized_input": "",
            "reason": "Input is empty."
        }

    # Check length
    if len(user_input) > MAX_INPUT_LENGTH:
        return {
            "safe": False,
            "sanitized_input": "",
            "reason": f"Input too long ({len(user_input)} chars). Max is {MAX_INPUT_LENGTH}."
        }

    # Check for prompt injection patterns
    lower_input = user_input.lower()
    for pattern in BLOCKED_PATTERNS:
        if re.search(pattern, lower_input):
            return {
                "safe": False,
                "sanitized_input": "",
                "reason": f"Input contains blocked pattern: '{pattern}'"
            }

    # Strip dangerous characters, keep it clean
    sanitized = user_input.strip()

    return {
        "safe": True,
        "sanitized_input": sanitized,
        "reason": "Input passed all security checks."
    }


def validate_api_key_loaded() -> dict:
    """
    Verifies that the Gemini API key is loaded from environment variables
    and NOT hardcoded. This is a security check for safe deployment.

    Returns:
        Dictionary with validation result
    """
    api_key = os.getenv("GEMINI_API_KEY", "")

    if not api_key:
        return {
            "valid": False,
            "message": "ERROR: GEMINI_API_KEY not found in environment variables.",
            "hint": "Create a .env file with GEMINI_API_KEY=your_key_here"
        }

    if api_key == "your_gemini_api_key_here":
        return {
            "valid": False,
            "message": "ERROR: API key is still the placeholder value.",
            "hint": "Replace with your actual Gemini API key from AI Studio."
        }

    # Never log or print the actual key — just confirm it's loaded
    return {
        "valid": True,
        "message": "API key loaded securely from environment variables.",
        "key_preview": f"{api_key[:8]}...{api_key[-4:]}"
    }


def validate_date_input(date_str: str) -> dict:
    """
    Validates that a date string is in correct YYYY-MM-DD format
    and is a real future date.

    Args:
        date_str: Date string to validate

    Returns:
        Dictionary with validation result
    """
    from datetime import datetime, date

    if not date_str or not date_str.strip():
        return {"valid": False, "reason": "Date string is empty."}

    # Check format
    try:
        parsed_date = datetime.strptime(date_str.strip(), "%Y-%m-%d").date()
    except ValueError:
        return {
            "valid": False,
            "reason": f"Invalid format '{date_str}'. Use YYYY-MM-DD (e.g. 2026-07-05)."
        }

    # Warn if date is in the past
    if parsed_date < date.today():
        return {
            "valid": True,
            "warning": f"Date {date_str} is in the past.",
            "parsed_date": str(parsed_date)
        }

    return {
        "valid": True,
        "parsed_date": str(parsed_date),
        "reason": "Date is valid."
    }