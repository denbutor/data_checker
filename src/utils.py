import re
from rapidfuzz import fuzz

def clean_text(text):
    if not isinstance(text, str): return ""
    return text.strip().lower()

def is_fuzzy_match(str1, str2, threshold=85):
    s1, s2 = clean_text(str1), clean_text(str2)
    if not s1 or not s2: return False
    return fuzz.token_sort_ratio(s1, s2) >= threshold

def word_in_text(word, text):
    pattern = rf"\b{re.escape(clean_text(word))}\b"
    return re.search(pattern, clean_text(text)) is not None

def extract_domain(email):
    if isinstance(email, str) and "@" in email:
        return email.split("@")[-1].split(".")[0].lower()
    return ""

# from rapidfuzz import fuzz, process
#
# def is_fuzzy_match(str1: str, str2: str, threshold: int = 80) -> bool:
#     if not str1 or not str2:
#         return False
#     return fuzz.token_sort_ratio(str1.lower(), str2.lower()) >= threshold
#
# def clean_text(text: str) -> str:
#     if not isinstance(text, str):
#         return ""
#     return text.strip().lower()
#
# def extract_domain(email: str) -> str:
#     if "@" in email:
#         return email.split("@")[-1].split(".")[0]
#     return ""