from src.utils import clean_text, word_in_text


class TitleValidator:
    def __init__(self, short_titles_path):
        self.synonyms = {
            "customer support": ["customer experience", "customer success", "client service", "customer relations"],
            "it": ["information technology", "is", "systems", "infrastructure", "digital"],
            "marketing": ["growth", "brand", "communications"]
        }

    def validate(self, row, req_data):
        title = clean_text(row.get('title', ''))
        req_func = clean_text(req_data.get('job_functions', 'any'))
        req_keywords = clean_text(req_data.get('keywords', ''))

        if "-" in req_keywords:
            excludes = [k.replace('-', '').strip() for k in req_keywords.split(',') if '-' in k]
            for ex in excludes:
                if word_in_text(ex, title):
                    return "INVALID", f"Title contains excluded keyword: {ex}"

        if req_func != "any":
            allowed = [req_func]
            for key, syns in self.synonyms.items():
                if key in req_func: allowed.extend(syns)

            if not any(word_in_text(term, title) for term in allowed):
                return "INVALID", "Job function mismatch"

        return "VALID", "Title matches requirements"

# class TitleValidator:
#     def __init__(self, short_titles_path: str):
#         # Мапінг синонімів (можна розширювати)
#         self.synonyms = {
#             "customer support": ["customer experience", "customer success", "client service", "customer relations"],
#             "client services": ["customer experience", "customer success", "client service", "account management"],
#             "it": ["information technology", "systems", "infrastructure", "technical"]
#         }
#
#     def validate(self, row, req_data: dict):
#         title = str(row.get('title', '')).lower()
#         req_func = req_data.get('job_functions', 'any').lower()
#
#         if req_func == "any":
#             return "VALID", ""
#
#         # Складаємо список всіх можливих назв функцій (оригінал + синоніми)
#         allowed_terms = [req_func]
#         for key, syn_list in self.synonyms.items():
#             if key in req_func:
#                 allowed_terms.extend(syn_list)
#
#         if any(term in title for term in allowed_terms):
#             return "VALID", ""
#
#         return "INVALID", "Job function mismatch (synonyms checked)"