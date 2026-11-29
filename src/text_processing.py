"""Text processing, Regex extraction, and NLP metrics utilities."""
import re
import string
import numpy as np
import pandas as pd

# Core soft skills dictionary for Q1
SOFT_SKILLS_KEYWORDS = {
    "communication", "teamwork", "leadership", "collaboration",
    "problem solving", "critical thinking", "adaptability", "creativity",
    "presentation", "storytelling", "negotiation", "time management",
    "interpersonal", "interpersonal skills", "mentoring", "flexibility",
    "work ethic", "attention to detail", "decision making", "organization"
}


def standardize_role(text: str) -> str:
    """Standardize role into Data Scientist, Data Engineer, Data Analyst, or Other.
    Use for the broad keyword audit in Exploration.
    """
    if not isinstance(text, str):
        return "Other"
    t = text.lower()
    if "engineer" in t:
        return "Data Engineer"
    elif "scientist" in t:
        return "Data Scientist"
    elif "analyst" in t or "analytics" in t:
        return "Data Analyst"
    return "Other"


_TITLE_ROLE_PATTERNS = {
    "Data Scientist": re.compile(r"\bdata[\s-]+scientists?\b|\bdata[\s-]+science\b", re.IGNORECASE),
    "Data Engineer": re.compile(r"\bdata[\s-]+engineers?\b|\bdata[\s-]+engineering\b", re.IGNORECASE),
    "Data Analyst": re.compile(r"\bdata[\s-]+analysts?\b|\bdata[\s-]+analytics\b", re.IGNORECASE),
}


def role_from_title(title: str) -> str:
    """Infer a coarse role from an explicit data-role phrase in the title."""
    if not isinstance(title, str):
        return "Other"
    matches = [role for role, pattern in _TITLE_ROLE_PATTERNS.items() if pattern.search(title)]
    return matches[0] if len(matches) == 1 else "Other"


def split_skills(skills_str: str) -> list[str]:
    """Parse comma-separated skill string into cleaned list of skills."""
    if not isinstance(skills_str, str) or not skills_str.strip():
        return []
    return [s.strip().lower() for s in skills_str.split(",") if s.strip()]


def normalize_skill_documents(documents) -> list[str]:
    """Normalize raw skill strings for the Q2 feature pipeline and duplicate audit."""
    role_pattern = re.compile(r"\bdata (?:analyst|engineer|scientist)s?\b")
    normalized = []
    for document in documents:
        skills = {
            skill for skill in split_skills(document)
            if not any(pattern.search(skill) for pattern in _TITLE_ROLE_PATTERNS.values())
        }
        normalized.append("|".join(sorted(skills)))
    return normalized


def classify_skills_ratio(skills_str: str) -> tuple[int, int, float]:
    """Calculate (soft_skill_count, total_skill_count, soft_skill_ratio).
    Used for Q1.
    """
    skills = split_skills(skills_str)
    total = len(skills)
    if total == 0:
        return 0, 0, np.nan
    soft_count = sum(1 for s in skills if s in SOFT_SKILLS_KEYWORDS)
    return soft_count, total, soft_count / total


def extract_nlp_metrics(text: str) -> dict:
    """Extract word count, unique word count, and Type-Token Ratio (TTR) for Q5.
    Formula: TTR = Unique Words / Total Words
    """
    if not isinstance(text, str) or not text.strip():
        return {"word_count": 0, "unique_words": 0, "ttr": np.nan}
    
    # Simple tokenization: lowercase, remove punctuation
    clean_text = text.lower().translate(str.maketrans("", "", string.punctuation))
    words = clean_text.split()
    total_words = len(words)
    if total_words == 0:
        return {"word_count": 0, "unique_words": 0, "ttr": np.nan}
    
    unique_words = len(set(words))
    ttr = unique_words / total_words
    return {
        "word_count": total_words,
        "unique_words": unique_words,
        "ttr": ttr
    }


def extract_years_experience(text: str, strict: bool = True) -> float:
    """Extract required years of experience from job summary text."""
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
