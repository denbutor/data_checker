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