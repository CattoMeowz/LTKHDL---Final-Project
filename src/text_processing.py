"""Text processing and Regex extraction utilities for Q3 and Q4."""
import re
import numpy as np
import pandas as pd


def extract_years_experience(text: str, strict: bool = True) -> float:
    """Extract required years of experience from job summary text.
    
    Parameters:
    - text: raw text string from job summary
    - strict: if True, requires proximity to experience/exp/yrs keywords.
              if False, matches broader numeric year mentions.
    Returns:
    - extracted years as float, or np.nan if not found.
    """
    if not isinstance(text, str) or not text.strip():
        return np.nan
    
    if strict:
        pattern = r"(?:(?:at\s+least|minimum|min|with)\s+)?(\d{1,2})(?:\+|\s*-\s*\d{1,2})?\s*(?:years?|yrs?)(?:\s+of)?\s+(?:experience|exp)"
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            val = float(match.group(1))
            return val if val <= 20 else np.nan
    else:
        pattern = r"(\d{1,2})\+?\s*(?:to|-)?\s*(?:\d{1,2})?\s*(?:years?|yrs?)"
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            val = float(match.group(1))
            return val if val <= 20 else np.nan
            
    return np.nan
