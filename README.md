### Installation
- git clone https://github.com/your-username/data-checker.git
- cd data-checker
- pip install -r requirements.txt
- python src/main.py

### Result Statuses
#### Each record receives one of five standardized statuses:
- VALID: Full compliance with all criteria (Location, Title, Email).
- INVALID: Clear non-compliance with the requirements (for example, the ice is located in the USA, and the requirement is the UK).
- CANNOT_VERIFY: Required data for analysis is missing (email, company name or position).
- RECHECK: The system is not sure about the result (for example, the location is not in the geo.txt dictionary).
- DUPLICATE: The string completely duplicates an already processed record.

### Technologies
- Python 3.10+
- Pandas: For processing and analyzing tabular data.
- RapidFuzz: For fast and accurate fuzzy comparison of strings.
- Regex (Regular Expressions): For precise city search and filtering of exceptions.