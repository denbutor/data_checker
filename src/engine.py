import pandas as pd
from src.parser import ReqParser
from src.validators.identity_v import validate_identity
from src.validators.location_v import LocationValidator
from src.validators.title_v import TitleValidator


class CheckerEngine:
    def __init__(self):
        self.duplicates_registry = set()
        self.loc_validator = LocationValidator("resources/geo.txt")
        self.title_validator = TitleValidator("resources/short_title.txt")

    def process_row(self, row):
        required = ['email', 'company', 'title']
        if any(pd.isna(row.get(f)) or str(row.get(f)).strip() in ["", "-", "n/a"] for f in required):
            return "CANNOT_VERIFY", "Missing critical data"

        clean_row = row.drop(['Result', 'Comment', 'result', 'comment'], errors='ignore')
        row_tuple = tuple(clean_row.fillna('').astype(str).values)
        if row_tuple in self.duplicates_registry:
            return "DUPLICATE", "Full row duplicate"
        self.duplicates_registry.add(row_tuple)

        req_str = str(row.get('req', ''))
        if "details in comments" in req_str.lower():
            req_str += " | " + str(row.get('comments', ''))

        req_data = ReqParser.parse(req_str)
        sub_status = str(row.get('sub status', '')).lower()

        if "geo" in sub_status or "country" in sub_status:
            return self.loc_validator.validate(row, req_data.get('geo', 'any'))

        if "title" in sub_status or "questionable" in sub_status:
            return self.title_validator.validate(row, req_data)

        if "priority" in sub_status or "email" in sub_status:
            return validate_identity(row)

        return "VALID", "Verified by rule-based logic"

    def run(self, df):
        df = df.drop(columns=['Result', 'Comment', 'result', 'comment'], errors='ignore')
        res_list, comm_list = [], []
        for i, row in df.iterrows():
            res, comm = self.process_row(row)
            res_list.append(res)
            comm_list.append(comm)
        df['Result'] = res_list
        df['Comment'] = comm_list
        return df

# import pandas as pd
# from src.parser import ReqParser
# from src.validators.identity_v import validate_identity
# from src.validators.location_v import LocationValidator
# from src.validators.title_v import TitleValidator
# from src.ai_module import AIValidator
#
#
# class CheckerEngine:
#     def __init__(self):
#         self.duplicates_registry = set()
#         self.loc_validator = LocationValidator("resources/geo.txt")
#         self.title_validator = TitleValidator("resources/short_title.txt")
#         self.ai_module = AIValidator()
#
#     def is_complex_req(self, req_string: str) -> bool:
#         # Визначаємо складні вимоги за наявністю груп або посилань на коментарі
#         indicators = ["1)", "2)", "see comment", "details in comments", "group", "check comments"]
#         return any(ind in req_string.lower() for ind in indicators) or len(req_string) > 400
#
#     def process_row(self, row):
#         # 1. CANNOT_VERIFY
#         required_fields = ['email', 'company', 'title']
#         if any(pd.isna(row.get(f)) or str(row.get(f)).strip() in ["", "-", "n/a"] for f in required_fields):
#             return "CANNOT_VERIFY", "Missing critical data"
#
#         # 2. DUPLICATE
#         clean_row = row.drop(['Result', 'Comment'], errors='ignore')
#         row_tuple = tuple(clean_row.fillna('').astype(str).values)
#         if row_tuple in self.duplicates_registry:
#             return "DUPLICATE", "Row duplicate"
#         self.duplicates_registry.add(row_tuple)
#
#         # 3. Підготовка вимог
#         req_string = str(row.get('req', ''))
#         extra_comments = str(row.get('comments', ''))
#         full_requirements = f"{req_string} | Comments: {extra_comments}"
#
#         sub_status = str(row.get('sub status', '')).lower()
#
#         # ГІБРИДНА ЛОГІКА: AI для складних випадків (Пункт 7 ТЗ)
#         if self.is_complex_req(full_requirements):
#             return self.ai_module.validate_complex(row.to_dict(), full_requirements)
#
#         # Стандартна логіка для простих випадків
#         req_data = ReqParser.parse(req_string)
#
#         if "priority" in sub_status or "email" in sub_status:
#             status, comm = validate_identity(row)
#             return status, comm if comm else "Identity verified"
#
#         if "geo" in sub_status or "country" in sub_status:
#             status, comm = self.loc_validator.validate(row, req_data.get('geo', 'any'))
#             return status, comm if comm else "Geo verified"
#
#         if "title" in sub_status:
#             status, comm = self.title_validator.validate(row, req_data)
#             return status, comm if comm else "Title verified"
#
#         return "VALID", "Verified by base logic"
#
#     def run(self, df: pd.DataFrame):
#         import time  # Додайте імпорт на початку файлу, якщо немає
#
#         df = df.drop(columns=['Result', 'Comment'], errors='ignore')
#         results, comments = [], []
#
#         for index, row in df.iterrows():
#             res, comm = self.process_row(row)
#             results.append(res)
#             comments.append(comm)
#
#             # Якщо був запит до AI, робимо паузу 1-2 секунди для стабільності
#             if self.is_complex_req(str(row.get('req', ''))):
#                 time.sleep(1.5)
#
#             if (index + 1) % 10 == 0:
#                 print(f"Оброблено {index + 1} рядків...")
#
#         df['Result'] = results
#         df['Comment'] = comments
#         return df