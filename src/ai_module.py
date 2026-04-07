# import os
# import json
# import time
# from openai import OpenAI, RateLimitError
# from dotenv import load_dotenv
#
# load_dotenv()
#
#
# class AIValidator:
#     def __init__(self):
#         api_key = os.getenv("OPENAI_API_KEY")
#         self.client = OpenAI(api_key=api_key) if api_key else None
#
#     def validate_complex(self, row_data: dict, full_req: str):
#         if not self.client:
#             return "RECHECK", "AI not configured (missing API Key)"
#
#         prompt = f"""
#         Analyze if the following Lead matches any group in the Requirements.
#         LEAD DATA:
#         - Title: {row_data.get('title')}
#         - Company: {row_data.get('company')}
#         - Location: {row_data.get('location')}
#
#         REQUIREMENTS:
#         {full_req}
#
#         RETURN ONLY JSON: {{"status": "VALID" or "INVALID", "reason": "short explanation"}}
#         """
#
#         # Спроби повтору при ліміті запитів
#         for attempt in range(3):
#             try:
#                 response = self.client.chat.completions.create(
#                     model="gpt-4o",
#                     messages=[{"role": "system", "content": "You are a professional B2B data validator."},
#                               {"role": "user", "content": prompt}],
#                     response_format={"type": "json_object"}
#                 )
#                 result = json.loads(response.choices[0].message.content)
#                 return result.get("status", "RECHECK"), result.get("reason", "AI analysis completed")
#
#             except RateLimitError:
#                 wait_time = (attempt + 1) * 20  # Чекаємо 20, 40 секунд
#                 print(f"Помилка 429 (Ліміт запитів). Чекаю {wait_time} сек...")
#                 time.sleep(wait_time)
#             except Exception as e:
#                 return "RECHECK", f"AI Error: {str(e)}"
#
#         return "RECHECK", "AI limit reached after retries"