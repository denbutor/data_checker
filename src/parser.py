import re


class ReqParser:
    @staticmethod
    def parse(req_string: str) -> dict:
        if not isinstance(req_string, str):
            return {}

        parts = req_string.split('|')
        parsed_data = {}

        for part in parts:
            if ':' in part:
                key, value = part.split(':', 1)
                parsed_data[key.strip().lower()] = value.strip()

        return parsed_data