"""Trích số năm kinh nghiệm được nêu trong mô tả tin (dùng cho Q6) và các tín hiệu từ tiêu đề."""
import re

import numpy as np
import pandas as pd

# "3+ years of experience", "4-5 years' experience", "at least 2 years of relevant professional experience"
# Con số phải đi kèm chữ "years" và từ "experience" nằm trong 60 ký tự sau đó, cùng một câu.
YEARS_PATTERN = re.compile(
    r"(\d{1,2})\s*\+?\s*(?:-|–|to)?\s*(\d{1,2})?\s*\+?\s*(?:years?|yrs?)\b([^.;\n]{0,60}?)experience",
    re.IGNORECASE,
)
MAX_PLAUSIBLE_YEARS = 15  # lớn hơn thường là câu giới thiệu công ty ("20 years of experience helping...")


def years_mentions(text) -> list[int]:
    """Mọi con số năm kinh nghiệm trong văn bản (lấy số đầu của khoảng "4-5 years")."""
    if not isinstance(text, str):
        return []
    found = [int(m.group(1)) for m in YEARS_PATTERN.finditer(text)]
    return [y for y in found if y <= MAX_PLAUSIBLE_YEARS]


def required_years(text, how: str = "max") -> float:
    """Số năm kinh nghiệm một tin yêu cầu.

    max   : con số lớn nhất được nêu, tức mức một ứng viên phải đáp ứng đủ (mặc định)
    min   : con số nhỏ nhất, mức sàn
    first : con số xuất hiện đầu tiên trong mô tả
    """
    found = years_mentions(text)
    if not found:
        return np.nan
    return float({"max": max(found), "min": min(found), "first": found[0]}[how])


_SENIOR_TITLE = re.compile(
    r"\b(senior|sr|lead|principal|staff|manager|director|head|vp|chief|architect)\b", re.IGNORECASE
)
_JUNIOR_TITLE = re.compile(
    r"\b(junior|jr|associate|intern|internship|entry|graduate|trainee|apprentice)\b", re.IGNORECASE
)


def title_cues(titles) -> pd.DataFrame:
    """Hai cột 0/1: tiêu đề có từ chỉ cấp cao (Senior, Lead...) hoặc cấp thấp (Junior, Intern...)."""
    s = pd.Series(titles).fillna("").astype(str)
    return pd.DataFrame(
        {
            "title_senior_word": s.str.contains(_SENIOR_TITLE).astype(int),
            "title_junior_word": s.str.contains(_JUNIOR_TITLE).astype(int),
        }
    )


def fill_empty(values):
    """Điền chuỗi rỗng cho giá trị khuyết để CountVectorizer đọc được (dùng trong Pipeline)."""
    return pd.Series(values).fillna("").astype(str)


def role_frame(titles) -> pd.DataFrame:
    """Vai trò suy từ tiêu đề (cùng quy tắc với Q1-Q5) dưới dạng một cột để mã hóa one-hot."""
    from src.text_processing import role_from_title

    return pd.DataFrame({"role": pd.Series(titles).map(role_from_title)})
